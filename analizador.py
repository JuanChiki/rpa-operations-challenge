#!/usr/bin/env python3
"""Analizador de anexos anonimizados del reto RPA Operations Analyst.

Lee tres anexos y genera un informe legible (SALIDA.txt):
  - Anexo A: log de radicación (niveles, primer ERROR en hora de Colombia).
  - Anexo B: CSV de rendimiento de bots (promedios, variaciones, éxito).
  - Anexo C: estado de colas RabbitMQ (colas bloqueadas y DLQ grandes).

Formatos REALES inspeccionados (ver notas en cada sección):
  A: "AAAA-MM-DD HH:MM:SS UTC NIVEL [componente] mensaje". Las líneas que
     empiezan con "#" son encabezado/notas. Una anotación entre corchetes,
     repartida en dos líneas, resume 187 mensajes repetidos.
  B: CSV con un bloque de comentarios "#" y líneas vacías antes del
     encabezado. Columnas: bot, cliente, nivel_servicio, schedule_esperado,
     fecha, ejecuciones_esperadas, ejecuciones_ok, ejecuciones_error,
     tasa_exito, duracion_promedio_min.
  C: texto con secciones "== PARTE n ==". La PARTE 1 es una tabla separada
     por espacios: cola, mensajes_listos, sin_confirmar, consumidores,
     edad_mensaje_mas_antiguo (esta última puede tener espacios).

Privacidad: ningún resultado conserva el texto de los mensajes del log y el
informe nunca reproduce líneas originales. Solo usa la biblioteca estándar.

Uso:
    python analizador.py --anexos anexos --salida SALIDA.txt
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta, timezone
from fractions import Fraction
from pathlib import Path
from typing import Iterable, Iterator, Optional

# --------------------------------------------------------------------------
# Constantes
# --------------------------------------------------------------------------
NIVELES = ("DEBUG", "INFO", "WARN", "ERROR", "FATAL")
ZONA_COLOMBIA = timezone(timedelta(hours=-5), "Colombia (UTC-5)")
UMBRAL_INCREMENTO_PCT = Fraction(50)  # alerta solo si es ESTRICTAMENTE mayor
UMBRAL_DLQ = 100                      # alerta solo si es ESTRICTAMENTE mayor
DIAS_REFERENCIA = 3
MAX_LINEAS_LISTADAS = 10
MARCA_MASCARA = "[ENMASCARADO]"
# Etiquetas que identifican DATOS DE PACIENTES (personales o clínicos).
ETIQUETAS_PERSONALES = frozenset({
    "paciente_id", "paciente", "nombre", "nombres", "apellido", "apellidos",
    "dx", "diagnostico", "diagnóstico", "cedula", "cédula", "documento",
    "telefono", "teléfono", "correo", "email", "direccion", "dirección"})
ETIQUETAS_IMPORTE = frozenset({"valor", "monto"})
MAX_LINEAS_PACIENTES = 200  # máximo de líneas enmascaradas que se muestran
# F5: clasificación de memoria (0-84 NORMAL, 85-94 ADVERTENCIA, 95-100 CRITICO).
UMBRAL_MEMORIA_ADVERTENCIA = 85
UMBRAL_MEMORIA_CRITICO = 95
# Formato admitido (anexo A): las mediciones las emite "host-monitor" y el OOM
# lo registra "kernel" con nivel ERROR. Otros componentes no se interpretan.
COMPONENTE_MEMORIA = "host-monitor"
COMPONENTE_OOM = "kernel"
NIVEL_OOM = "ERROR"
MAX_MEDICIONES_MOSTRADAS = 50
# Formatos reales del anexo A (se comparan siempre al INICIO del mensaje):
#   "Uso de memoria en <host>: 91% (14.6 GB / 16 GB)"
#   "Out of memory: Killed process <pid> (<nombre>) total-vm:..."
PATRON_MEMORIA_MARCA = re.compile(r"^\s*uso de memoria\b", re.IGNORECASE)
PATRON_MEMORIA_PCT = re.compile(
    # (?=\s|$): tras el "%" debe haber un espacio o el fin del mensaje, para no
    # aceptar "95%%" ni "95%abc" como si fueran "95%".
    r"^\s*uso de memoria\b[^:]*:\s*(?P<pct>\d{1,3})\s*%(?=\s|$)", re.IGNORECASE)
PATRON_OOM = re.compile(r"^\s*out of memory\s*:\s*killed process\b", re.IGNORECASE)
COMPONENTE_SEGURO = re.compile(r"[A-Za-z0-9_.\-]{1,40}")
VALORES_YA_ENMASCARADOS = {"REDACTADO", "ENMASCARADO"}

ARCHIVO_A = "anexo_a.log"
ARCHIVO_B = "anexo_b.csv"
ARCHIVO_C = "anexo_c.txt"

# --------------------------------------------------------------------------
# Utilidades comunes
# --------------------------------------------------------------------------


def _mensaje_error_lectura(exc: Exception, ruta: Path) -> str:
    """Describe un error de lectura sin revelar contenido del archivo."""
    nombre = ruta.name
    if isinstance(exc, FileNotFoundError):
        return f"No se encontró el archivo '{nombre}'."
    if isinstance(exc, IsADirectoryError):
        return f"'{nombre}' es una carpeta, no un archivo."
    if isinstance(exc, PermissionError):
        return f"No hay permiso para leer '{nombre}'."
    if isinstance(exc, UnicodeDecodeError):
        return f"'{nombre}' no está en UTF-8 válido; no se procesó."
    return f"No se pudo leer '{nombre}' por un error del sistema de archivos."


def a_hora_colombia(momento_utc: datetime) -> datetime:
    """Convierte un datetime ingenuo, que representa UTC, a hora de Colombia."""
    return momento_utc.replace(tzinfo=timezone.utc).astimezone(ZONA_COLOMBIA)


# --------------------------------------------------------------------------
# Privacidad: detección y enmascaramiento
# --------------------------------------------------------------------------
# Campos conocidos por el formato real (paciente_id, nombre, dx, valor,
# payload) más variantes razonables. NO se afirma cobertura completa: solo
# se cubren estas etiquetas y los patrones de abajo.
_ETIQUETAS = (
    r"paciente_id|paciente|nombres?|apellidos?|dx|diagn[oó]stico|c[eé]dula|"
    r"documento|tel[eé]fono|correo|email|direcci[oó]n|valor|monto|payload"
)
PATRON_CAMPO = re.compile(
    rf'(?P<campo>\b(?:{_ETIQUETAS})\b)["\x27]?(?P<sep>\s*[=:]\s*)'
    r'(?P<valor>"[^"]*"|\[[^\]]*\]|\{[^}]*\}|\x27[^\x27]*\x27|\S+)',
    re.IGNORECASE,
)
# Formato real en mensajes INFO: "valor 987654321" (etiqueta + espacio + cifra).
PATRON_VALOR_SUELTO = re.compile(
    r"(?P<campo>\b(?:valor|monto)\b)(?P<sep>\s+)(?P<valor>\$?\d[\d.,]*)",
    re.IGNORECASE,
)
PATRON_CORREO = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def _ya_enmascarado(valor: str) -> bool:
    limpio = valor.strip().strip("\"'").strip("[]{}").strip()
    return limpio.upper() in VALORES_YA_ENMASCARADOS


def _solapa(tramo: tuple, ocupados: list) -> bool:
    return any(tramo[0] < o[1] and o[0] < tramo[1] for o in ocupados)


def buscar_campos_sensibles(texto: str) -> list[tuple[str, bool]]:
    """Devuelve (etiqueta, ya_enmascarado) por cada dato sensible hallado.

    Nunca devuelve el valor. Un mismo tramo de texto se cuenta una sola vez,
    aunque lo reconozcan varios patrones (p. ej. correo=x@y.z).
    """
    hallazgos: list[tuple] = []  # (posición, etiqueta, ya_enmascarado)
    ocupados: list[tuple] = []
    for patron in (PATRON_CAMPO, PATRON_VALOR_SUELTO, PATRON_CORREO):
        for m in patron.finditer(texto):
            if _solapa(m.span(), ocupados):
                continue
            ocupados.append(m.span())
            if patron is PATRON_CAMPO:
                hallazgos.append((m.start(), m["campo"].lower(),
                                  _ya_enmascarado(m["valor"])))
            elif patron is PATRON_VALOR_SUELTO:
                hallazgos.append((m.start(), m["campo"].lower(), False))
            else:
                hallazgos.append((m.start(), "correo", False))
    hallazgos.sort(key=lambda h: h[0])  # orden de aparición en la línea
    return [(etiqueta, ya) for _, etiqueta, ya in hallazgos]


def enmascarar_datos(texto: str) -> str:
    """Sustituye por una marca los valores de los campos sensibles."""
    texto = PATRON_CAMPO.sub(
        lambda m: f"{m['campo']}{m['sep']}{MARCA_MASCARA}", texto)
    texto = PATRON_VALOR_SUELTO.sub(
        lambda m: f"{m['campo']}{m['sep']}{MARCA_MASCARA}", texto)
    return PATRON_CORREO.sub(MARCA_MASCARA, texto)


# --------------------------------------------------------------------------
# Anexo A — Logs
# --------------------------------------------------------------------------
PATRON_EVENTO = re.compile(
    r"^(?P<fecha>\d{4}-\d{2}-\d{2})[ T](?P<hora>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<zona>[A-Z]{2,5})\s+(?P<nivel>[A-Z]+)\s+"
    r"\[(?P<componente>[^\]]*)\]\s?(?P<mensaje>.*)$"
)
PATRON_ANOTACION = re.compile(r"^\[\.\.\.\s*(?P<n>\d+)\s+l[ií]neas?\b",
                              re.IGNORECASE)
PATRON_VENTANA = re.compile(
    r"entre\s+(\d{2}:\d{2}:\d{2})\s+y\s+(\d{2}:\d{2}:\d{2})")
MAX_LINEAS_ANOTACION = 5


@dataclass(frozen=True)
class EventoLog:
    """Evento de log SIN el texto del mensaje (privacidad)."""
    linea: int
    nivel: str
    componente: str
    momento_utc: Optional[datetime]
    problema: Optional[str]  # None, "fecha" o "zona"
    sensibles: tuple = ()    # ((etiqueta, ya_enmascarado), ...) en orden
    marca_tiempo: str = ""   # "AAAA-MM-DD HH:MM:SS": solo dígitos (regex)
    zona: str = ""           # solo letras mayúsculas (regex)
    memoria_pct: Optional[int] = None   # porcentaje de memoria válido (0-100)
    memoria_invalida: bool = False      # había medición, pero no interpretable
    es_oom: bool = False                # evento explícito de agotamiento de memoria


@dataclass(frozen=True)
class LineaEnmascarada:
    # Representación SEGURA de una línea con datos de pacientes.
    # Solo contiene metadatos validados y los nombres de las etiquetas
    # reconocidas. Los valores originales nunca se guardan.
    linea: int
    marca_tiempo: str
    zona: str
    nivel: str
    componente: str
    etiquetas: tuple


@dataclass
class AnotacionRepeticion:
    linea: int
    mensajes_resumidos: int
    ventana_utc: Optional[tuple]          # (inicio, fin) o None
    errores_explicitos_en_ventana: Optional[int]  # None = no determinable


@dataclass(frozen=True)
class MedicionMemoria:
    momento_utc: datetime
    porcentaje: int
    clasificacion: str
    linea: int


@dataclass
class ResultadoMemoria:
    # Resultado consolidado del análisis de memoria. No guarda mensajes originales.
    mediciones: list = field(default_factory=list)   # válidas y con fecha, ordenadas
    primera_advertencia: Optional[MedicionMemoria] = None  # primera en el rango 85-94 %
    primera_critica: Optional[MedicionMemoria] = None      # primera con >= 95 %
    consumo_maximo: Optional[MedicionMemoria] = None
    timestamp_oom: Optional[datetime] = None               # primer OOM explícito
    cantidad_oom: int = 0
    anticipacion_advertencia: Optional[timedelta] = None
    anticipacion_critica: Optional[timedelta] = None
    clasificacion_final: str = "SIN_DATOS"
    mediciones_invalidas: int = 0
    mediciones_sin_fecha: int = 0
    advertencias: list = field(default_factory=list)


@dataclass
class ResultadoLogs:
    leido: bool = False
    error: Optional[str] = None
    conteo_niveles: dict = field(default_factory=lambda: dict.fromkeys(NIVELES, 0))
    total_eventos: int = 0
    primer_error_utc: Optional[datetime] = None
    primer_error_colombia: Optional[datetime] = None
    motivo_sin_primer_error: Optional[str] = None
    anotaciones: list = field(default_factory=list)
    errores_sin_fecha: int = 0
    lineas_comentario: int = 0
    campos_sensibles: dict = field(default_factory=dict)
    eventos_con_sensibles: int = 0
    sensibles_sin_enmascarar: int = 0
    personales_sin_enmascarar: int = 0
    importes_sin_enmascarar: int = 0
    lineas_pacientes: list = field(default_factory=list)
    total_lineas_pacientes: int = 0
    advertencias: list = field(default_factory=list)
    memoria: Optional["ResultadoMemoria"] = None


def _componente_seguro(texto: str) -> str:
    # El componente solo se muestra si tiene forma de identificador técnico.
    return texto if COMPONENTE_SEGURO.fullmatch(texto) else "componente-no-mostrado"


def extraer_memoria(texto: str) -> tuple:
    """Busca una medición de memoria al inicio del mensaje.

    Devuelve (encontrada, porcentaje):
      (False, None)  la línea no contiene medición
      (True, 91)     medición válida (entero de 0 a 100)
      (True, None)   había medición, pero es inválida (texto, negativo, > 100...)
    """
    if not PATRON_MEMORIA_MARCA.match(texto):
        return (False, None)
    m = PATRON_MEMORIA_PCT.match(texto)
    if m is None:
        return (True, None)
    porcentaje = int(m["pct"])
    return (True, porcentaje) if 0 <= porcentaje <= 100 else (True, None)


def detectar_oom(texto: str) -> bool:
    """True solo para la firma explícita del evento OOM, al inicio del mensaje.

    Una mención posterior ("se registró un OOM previo") o un error cualquiera
    no cuentan.
    """
    return PATRON_OOM.match(texto) is not None


def clasificar_memoria(porcentaje: int) -> str:
    """Devuelve "NORMAL", "ADVERTENCIA" o "CRITICO". Lanza ValueError si el
    porcentaje no es un entero entre 0 y 100."""
    if isinstance(porcentaje, bool) or not isinstance(porcentaje, int) \
            or not 0 <= porcentaje <= 100:
        raise ValueError("El porcentaje de memoria debe ser un entero entre 0 y 100.")
    if porcentaje >= UMBRAL_MEMORIA_CRITICO:
        return "CRITICO"
    if porcentaje >= UMBRAL_MEMORIA_ADVERTENCIA:
        return "ADVERTENCIA"
    return "NORMAL"


def parsear_linea_log(linea: str, numero: int = 0) -> Optional[EventoLog]:
    """Interpreta una línea de evento. Devuelve None si no tiene el formato.

    El nivel se toma del campo que sigue a la zona horaria, no de buscar la
    palabra en el mensaje. El mensaje se analiza solo para detectar datos
    sensibles y se descarta.
    """
    m = PATRON_EVENTO.match(linea.strip())
    if m is None:
        return None
    momento: Optional[datetime] = None
    problema: Optional[str] = None
    if m["zona"] != "UTC":
        problema = "zona"
    else:
        try:
            momento = datetime.strptime(f"{m['fecha']} {m['hora']}",
                                        "%Y-%m-%d %H:%M:%S")
        except ValueError:
            problema = "fecha"
    componente = m["componente"].lower()
    if componente == COMPONENTE_MEMORIA:
        encontrada, memoria = extraer_memoria(m["mensaje"])
    else:
        encontrada, memoria = (False, None)
    es_oom = (componente == COMPONENTE_OOM and m["nivel"] == NIVEL_OOM
              and detectar_oom(m["mensaje"]))
    return EventoLog(
        linea=numero,
        nivel=m["nivel"],
        componente=_componente_seguro(m["componente"]),
        momento_utc=momento,
        problema=problema,
        sensibles=tuple(buscar_campos_sensibles(m["mensaje"])),
        marca_tiempo=f"{m['fecha']} {m['hora']}",
        zona=m["zona"],
        memoria_pct=memoria,
        memoria_invalida=encontrada and memoria is None,
        es_oom=es_oom,
    )


def _resolver_anotacion(numero: int, texto: str, fecha_ref: Optional[date],
                        momentos_error: list) -> AnotacionRepeticion:
    """Interpreta una anotación de mensajes repetidos y comprueba si esos
    mensajes aparecen individualmente (eventos ERROR dentro de su ventana)."""
    cantidad = int(PATRON_ANOTACION.match(texto)["n"])
    ventana = None
    explicitos: Optional[int] = None
    m = PATRON_VENTANA.search(texto)
    if m and fecha_ref is not None:
        try:
            inicio = datetime.combine(fecha_ref, time.fromisoformat(m.group(1)))
            fin = datetime.combine(fecha_ref, time.fromisoformat(m.group(2)))
        except ValueError:
            return AnotacionRepeticion(numero, cantidad, None, None)
        if fin < inicio:
            fin += timedelta(days=1)
        ventana = (inicio, fin)
        explicitos = sum(1 for t in momentos_error if inicio < t < fin)
    return AnotacionRepeticion(numero, cantidad, ventana, explicitos)


def analizar_riesgo_memoria(eventos: Iterable) -> ResultadoMemoria:
    """Consolida las mediciones de memoria y el OOM de una lista de EventoLog.

    La anticipación solo usa mediciones ANTERIORES al primer OOM. Sin OOM no se
    calcula anticipación (no se inventa).
    """
    res = ResultadoMemoria()
    validas: list = []
    momentos_oom: list = []
    oom_sin_fecha = 0
    for e in eventos:
        if e.memoria_invalida:
            res.mediciones_invalidas += 1
        elif e.memoria_pct is not None:
            if e.momento_utc is None:
                res.mediciones_sin_fecha += 1
            else:
                validas.append(MedicionMemoria(
                    e.momento_utc, e.memoria_pct,
                    clasificar_memoria(e.memoria_pct), e.linea))
        if e.es_oom:
            if e.momento_utc is None:
                oom_sin_fecha += 1
            else:
                momentos_oom.append(e.momento_utc)

    validas.sort(key=lambda x: (x.momento_utc, x.linea))
    res.mediciones = validas
    if validas:
        res.consumo_maximo = max(validas, key=lambda x: x.porcentaje)  # el más temprano
        res.clasificacion_final = clasificar_memoria(res.consumo_maximo.porcentaje)
        res.primera_advertencia = next(
            (x for x in validas if x.clasificacion == "ADVERTENCIA"), None)
        res.primera_critica = next(
            (x for x in validas if x.porcentaje >= UMBRAL_MEMORIA_CRITICO), None)

    res.cantidad_oom = len(momentos_oom) + oom_sin_fecha
    if momentos_oom:
        res.timestamp_oom = min(momentos_oom)
        if res.primera_advertencia and res.primera_advertencia.momento_utc < res.timestamp_oom:
            res.anticipacion_advertencia = (
                res.timestamp_oom - res.primera_advertencia.momento_utc)
        if res.primera_critica and res.primera_critica.momento_utc < res.timestamp_oom:
            res.anticipacion_critica = res.timestamp_oom - res.primera_critica.momento_utc
        posteriores = sum(1 for x in validas if x.momento_utc >= res.timestamp_oom)
        if posteriores:
            res.advertencias.append(
                f"{posteriores} medición(es) en o después del OOM no se usan para "
                "calcular la anticipación.")
    if len(momentos_oom) > 1:
        res.advertencias.append(
            f"Hay {len(momentos_oom)} eventos OOM; se usa el primero.")
    if oom_sin_fecha:
        res.advertencias.append(
            f"{oom_sin_fecha} evento(s) OOM sin fecha interpretable no se usan.")
    if res.mediciones_invalidas:
        res.advertencias.append(
            f"{res.mediciones_invalidas} medición(es) de memoria inválida(s) excluida(s).")
    if res.mediciones_sin_fecha:
        res.advertencias.append(
            f"{res.mediciones_sin_fecha} medición(es) sin fecha interpretable excluida(s).")
    return res


def _analizar_lineas_log(lineas: Iterable[str]) -> ResultadoLogs:
    res = ResultadoLogs()
    conteo = dict.fromkeys(NIVELES, 0)
    nivel_desconocido = sin_fecha = sin_zona = errores_sin_fecha = 0
    mal_formadas: list[int] = []
    momentos_error: list[datetime] = []
    eventos_memoria: list = []
    primer_error: Optional[tuple] = None  # (momento, linea)
    anotaciones_crudas: list[tuple] = []
    buffer_anot: Optional[list[str]] = None
    inicio_anot = 0
    fecha_anot: Optional[date] = None
    ultima_fecha: Optional[date] = None
    previo: Optional[datetime] = None
    desordenado = False
    anotacion_sin_cerrar = False

    for n, cruda in enumerate(lineas, start=1):
        linea = cruda.strip()
        if not linea:
            continue
        if buffer_anot is not None:  # continuación de una anotación
            if PATRON_EVENTO.match(linea):
                # Es un evento real: la anotación quedó sin cerrar.
                anotacion_sin_cerrar = True
                anotaciones_crudas.append(
                    (inicio_anot, " ".join(buffer_anot), fecha_anot))
                buffer_anot = None  # y esta línea se procesa como evento
            else:
                buffer_anot.append(linea)
                if linea.endswith("]") or len(buffer_anot) >= MAX_LINEAS_ANOTACION:
                    anotacion_sin_cerrar |= not linea.endswith("]")
                    anotaciones_crudas.append(
                        (inicio_anot, " ".join(buffer_anot), fecha_anot))
                    buffer_anot = None
                continue
        if linea.startswith("#"):
            res.lineas_comentario += 1
            continue
        if PATRON_ANOTACION.match(linea):
            inicio_anot, fecha_anot = n, ultima_fecha
            if linea.endswith("]"):
                anotaciones_crudas.append((n, linea, ultima_fecha))
            else:
                buffer_anot = [linea]
            continue

        evento = parsear_linea_log(linea, n)
        if evento is None:
            mal_formadas.append(n)
            continue
        if evento.memoria_pct is not None or evento.memoria_invalida or evento.es_oom:
            eventos_memoria.append(evento)

        if evento.nivel in conteo:
            conteo[evento.nivel] += 1
        else:
            nivel_desconocido += 1
        if evento.problema == "fecha":
            sin_fecha += 1
        elif evento.problema == "zona":
            sin_zona += 1
        if evento.sensibles:
            res.eventos_con_sensibles += 1
        for etiqueta, ya_enmascarado in evento.sensibles:
            res.campos_sensibles[etiqueta] = res.campos_sensibles.get(etiqueta, 0) + 1
            if not ya_enmascarado:
                res.sensibles_sin_enmascarar += 1
                if etiqueta in ETIQUETAS_PERSONALES:
                    res.personales_sin_enmascarar += 1
                elif etiqueta in ETIQUETAS_IMPORTE:
                    res.importes_sin_enmascarar += 1
        etiquetas = tuple(e for e, _ in evento.sensibles)
        if any(e in ETIQUETAS_PERSONALES for e in etiquetas):
            res.total_lineas_pacientes += 1
            if len(res.lineas_pacientes) < MAX_LINEAS_PACIENTES:
                nivel_seguro = evento.nivel if evento.nivel in NIVELES else "NIVEL-NO-RECONOCIDO"
                res.lineas_pacientes.append(LineaEnmascarada(
                    n, evento.marca_tiempo, evento.zona, nivel_seguro,
                    evento.componente, etiquetas))

        momento = evento.momento_utc
        if momento is not None:
            ultima_fecha = momento.date()
            if previo is not None and momento < previo:
                desordenado = True
            previo = momento
        if evento.nivel == "ERROR":
            if momento is None:
                errores_sin_fecha += 1
            else:
                momentos_error.append(momento)
                if primer_error is None or (momento, n) < primer_error:
                    primer_error = (momento, n)

    if buffer_anot is not None:  # el archivo terminó dentro de una anotación
        anotaciones_crudas.append((inicio_anot, " ".join(buffer_anot), fecha_anot))
        anotacion_sin_cerrar = True

    res.conteo_niveles = conteo
    res.total_eventos = sum(conteo.values()) + nivel_desconocido
    res.errores_sin_fecha = errores_sin_fecha
    res.memoria = analizar_riesgo_memoria(eventos_memoria)
    res.anotaciones = [_resolver_anotacion(n, t, f, momentos_error)
                       for n, t, f in anotaciones_crudas]
    _fijar_primer_error(res, primer_error, conteo["ERROR"], errores_sin_fecha)

    if res.total_eventos == 0:
        res.error = "El archivo no contiene eventos reconocibles (vacío o formato distinto)."
        return res
    res.leido = True
    _agregar_advertencias_log(res, mal_formadas, nivel_desconocido, sin_fecha,
                              sin_zona, desordenado, anotacion_sin_cerrar)
    return res


def _fijar_primer_error(res: ResultadoLogs, primer: Optional[tuple],
                        total_error: int, sin_fecha: int) -> None:
    if primer is not None:
        res.primer_error_utc = primer[0]
        res.primer_error_colombia = a_hora_colombia(primer[0])
    elif total_error == 0:
        res.motivo_sin_primer_error = "No hay eventos ERROR en el archivo."
    else:
        res.motivo_sin_primer_error = (
            f"Hay {sin_fecha} evento(s) ERROR, pero su fecha u hora no se "
            "pudo interpretar como UTC.")


def _agregar_advertencias_log(res: ResultadoLogs, mal_formadas: list,
                              desconocido: int, sin_fecha: int, sin_zona: int,
                              desordenado: bool, sin_cerrar: bool) -> None:
    adv = res.advertencias
    if mal_formadas:
        lista = ", ".join(map(str, mal_formadas[:MAX_LINEAS_LISTADAS]))
        extra = " (y más)" if len(mal_formadas) > MAX_LINEAS_LISTADAS else ""
        adv.append(f"{len(mal_formadas)} línea(s) con formato no reconocido, "
                   f"ignoradas (líneas {lista}{extra}).")
    if desconocido:
        adv.append(f"{desconocido} evento(s) con nivel no reconocido: no se "
                   "suman a los cinco niveles.")
    if sin_fecha:
        adv.append(f"{sin_fecha} evento(s) con fecha u hora inválida.")
    if sin_zona:
        adv.append(f"{sin_zona} evento(s) con zona horaria distinta de UTC: "
                   "no se convirtieron.")
    if desordenado:
        adv.append("Los eventos no están en orden cronológico; el primer ERROR "
                   "se eligió por fecha y no por posición.")
    if sin_cerrar:
        adv.append("Una anotación de mensajes repetidos no tiene cierre claro.")
    for a in res.anotaciones:
        if a.errores_explicitos_en_ventana is None:
            adv.append(f"No se pudo determinar si los {a.mensajes_resumidos} "
                       "mensajes repetidos aparecen individualmente.")


def analizar_logs(ruta) -> ResultadoLogs:
    """Analiza el anexo A línea por línea. Nunca devuelve texto original."""
    ruta = Path(ruta)
    try:
        with ruta.open("r", encoding="utf-8-sig") as archivo:
            return _analizar_lineas_log(archivo)
    except (OSError, UnicodeDecodeError) as exc:
        return ResultadoLogs(error=_mensaje_error_lectura(exc, ruta))


# --------------------------------------------------------------------------
# Anexo B — Rendimiento de bots
# --------------------------------------------------------------------------
PATRON_NOMBRE_BOT = re.compile(r"[A-Za-z0-9_.\-]{1,64}")
COLUMNAS_REQUERIDAS = ("bot", "fecha", "ejecuciones_esperadas", "ejecuciones_ok",
                       "ejecuciones_error", "tasa_exito", "duracion_promedio_min")


@dataclass(frozen=True)
class RegistroBot:
    bot: str
    fecha: date
    esperadas: int
    ok: int
    error: int
    tasa_reportada: Optional[int]
    duracion: Fraction


@dataclass(frozen=True)
class DiaExito:
    fecha: date
    esperadas: int
    ok: int
    error: int
    porcentaje: float


@dataclass
class ResultadoBot:
    bot: str
    dias_referencia: list = field(default_factory=list)
    promedio_referencia: Optional[float] = None
    ultimo_dia: Optional[date] = None
    duracion_ultimo_dia: Optional[float] = None
    variacion_pct: Optional[float] = None
    incremento_relevante: bool = False
    motivo_sin_variacion: Optional[str] = None
    dias_sin_programacion: list = field(default_factory=list)
    dias_exito_inferior: list = field(default_factory=list)
    advertencias: list = field(default_factory=list)


@dataclass
class ResultadoRendimiento:
    leido: bool = False
    error: Optional[str] = None
    bots: list = field(default_factory=list)
    registros_validos: int = 0
    registros_excluidos: int = 0
    advertencias: list = field(default_factory=list)


def calcular_variacion(duracion, promedio) -> Optional[Fraction]:
    """((duracion / promedio) - 1) * 100, exacta. None si no es calculable."""
    if promedio is None or promedio == 0:
        return None
    return (Fraction(duracion) / Fraction(promedio) - 1) * 100


def es_incremento_relevante(variacion: Optional[Fraction]) -> bool:
    """True solo si la variación es ESTRICTAMENTE mayor al 50 %."""
    return variacion is not None and variacion > UMBRAL_INCREMENTO_PCT


def promedio_referencia(duraciones: list) -> Optional[Fraction]:
    if not duraciones:
        return None
    return sum((Fraction(d) for d in duraciones), Fraction(0)) / len(duraciones)


def _entero_no_negativo(texto: str) -> Optional[int]:
    return int(texto) if re.fullmatch(r"\d+", texto or "") else None


def _validar_fila(fila: dict) -> tuple:
    """Devuelve (RegistroBot | None, [nombres de campos inválidos])."""
    malos: list[str] = []
    bot = (fila.get("bot") or "").strip()
    if not PATRON_NOMBRE_BOT.fullmatch(bot):
        malos.append("bot")
    try:
        fecha = datetime.strptime(fila.get("fecha", ""), "%Y-%m-%d").date()
    except ValueError:
        fecha = None
        malos.append("fecha")
    numeros = {}
    for campo in ("ejecuciones_esperadas", "ejecuciones_ok", "ejecuciones_error"):
        numeros[campo] = _entero_no_negativo(fila.get(campo, ""))
        if numeros[campo] is None:
            malos.append(campo)
    texto_dur = fila.get("duracion_promedio_min", "")
    duracion = (Fraction(texto_dur)
                if re.fullmatch(r"\d+(\.\d+)?", texto_dur or "") else None)
    if duracion is not None:
        try:
            float(duracion)
        except OverflowError:
            duracion = None
    if duracion is None:
        malos.append("duracion_promedio_min")
    if malos:
        return None, malos
    m = re.fullmatch(r"(\d{1,3})\s*%", fila.get("tasa_exito", ""))
    tasa = int(m.group(1)) if m and int(m.group(1)) <= 100 else None
    return RegistroBot(bot, fecha, numeros["ejecuciones_esperadas"],
                       numeros["ejecuciones_ok"], numeros["ejecuciones_error"],
                       tasa, duracion), []


def _lineas_de_datos(lineas: Iterable[str], estado: dict) -> Iterator[str]:
    """Quita comentarios '#' y líneas vacías; guarda el número de línea."""
    for n, cruda in enumerate(lineas, start=1):
        if cruda.strip() and not cruda.lstrip().startswith("#"):
            estado["linea"] = n
            yield cruda


def _seleccionar_referencia(registros: list) -> tuple:
    """Primeros 3 días CON ejecuciones programadas. Devuelve (ref, excluidos)."""
    referencia, excluidos = [], []
    for r in registros:  # ya ordenados por fecha
        if len(referencia) == DIAS_REFERENCIA:
            break
        (referencia if r.esperadas > 0 else excluidos).append(r)
    return referencia, excluidos


def _analizar_bot(nombre: str, registros: list) -> ResultadoBot:
    registros = sorted(registros, key=lambda r: r.fecha)
    res = ResultadoBot(bot=nombre)
    res.dias_sin_programacion = [r.fecha for r in registros if r.esperadas == 0]

    referencia, _ = _seleccionar_referencia(registros)
    res.dias_referencia = [r.fecha for r in referencia]
    prom = promedio_referencia([r.duracion for r in referencia])
    if 0 < len(referencia) < DIAS_REFERENCIA:
        res.advertencias.append(
            f"Solo hay {len(referencia)} día(s) de referencia con ejecuciones "
            f"programadas (se esperaban {DIAS_REFERENCIA}).")
    res.promedio_referencia = float(prom) if prom is not None else None

    ultimo = registros[-1]
    res.ultimo_dia = ultimo.fecha
    if ultimo.esperadas == 0:
        res.motivo_sin_variacion = ("El último día no tenía ejecuciones "
                                    "programadas; no se compara.")
    elif prom is None:
        res.motivo_sin_variacion = "No hay días de referencia; no se puede calcular."
    elif prom == 0:
        res.motivo_sin_variacion = "El promedio de referencia es 0; no se puede calcular."
    else:
        res.duracion_ultimo_dia = float(ultimo.duracion)
        variacion = calcular_variacion(ultimo.duracion, prom)
        res.variacion_pct = float(variacion)
        res.incremento_relevante = es_incremento_relevante(variacion)

    for r in registros:
        if r.esperadas == 0:
            if r.ok or r.error:
                res.advertencias.append(
                    f"{r.fecha}: hay ejecuciones registradas con 0 esperadas "
                    "(registro inconsistente).")
            continue  # sin programación: no es fallo
        if r.tasa_reportada is None:
            res.advertencias.append(f"{r.fecha}: tasa_exito ausente o inválida.")
        if r.ok + r.error < r.esperadas:
            res.advertencias.append(
                f"{r.fecha}: hay ejecuciones esperadas sin resultado registrado.")
        if r.ok < r.esperadas:
            res.dias_exito_inferior.append(
                DiaExito(r.fecha, r.esperadas, r.ok, r.error,
                         100 * r.ok / r.esperadas))
        if r.tasa_reportada is not None and abs(
                round(100 * r.ok / r.esperadas) - r.tasa_reportada) > 1:
            res.advertencias.append(
                f"{r.fecha}: la tasa reportada no coincide con ok/esperadas.")
        if r.ok + r.error > r.esperadas:
            res.advertencias.append(
                f"{r.fecha}: ok + error supera las ejecuciones esperadas.")
    return res


def _analizar_lineas_rendimiento(lineas: Iterable[str]) -> ResultadoRendimiento:
    res = ResultadoRendimiento()
    estado = {"linea": 0}
    lector = csv.reader(_lineas_de_datos(lineas, estado))
    encabezado = next(lector, None)
    if encabezado is None:
        res.error = "El archivo está vacío o solo tiene comentarios."
        return res
    encabezado = [c.strip() for c in encabezado]
    faltan = [c for c in COLUMNAS_REQUERIDAS if c not in encabezado]
    if faltan:
        res.error = "Faltan columnas requeridas: " + ", ".join(faltan) + "."
        return res

    repetidas = [c for c in COLUMNAS_REQUERIDAS if encabezado.count(c) > 1]
    if repetidas:
        res.error = "Columnas repetidas en el encabezado: " + ", ".join(repetidas) + "."
        return res

    por_bot: dict[str, list] = {}
    vistos: set = set()
    for celdas in lector:
        n = estado["linea"]
        if len(celdas) != len(encabezado):
            res.registros_excluidos += 1
            res.advertencias.append(
                f"Línea {n}: número de columnas distinto al encabezado; excluida.")
            continue
        fila = dict(zip(encabezado, (c.strip() for c in celdas)))
        registro, malos = _validar_fila(fila)
        if registro is None:
            res.registros_excluidos += 1
            res.advertencias.append(
                f"Línea {n}: valor ausente o inválido en {', '.join(malos)}; excluida.")
            continue
        clave = (registro.bot, registro.fecha)
        if clave in vistos:
            res.registros_excluidos += 1
            res.advertencias.append(
                f"Línea {n}: bot y fecha duplicados; se conserva el primer registro.")
            continue
        vistos.add(clave)
        por_bot.setdefault(registro.bot, []).append(registro)
        res.registros_validos += 1

    if not por_bot:
        res.error = "No hay registros válidos para analizar."
        return res
    res.bots = [_analizar_bot(b, regs) for b, regs in por_bot.items()]
    res.leido = True
    return res


def analizar_rendimiento(ruta) -> ResultadoRendimiento:
    ruta = Path(ruta)
    try:
        with ruta.open("r", encoding="utf-8-sig", newline="") as archivo:
            return _analizar_lineas_rendimiento(archivo)
    except (OSError, UnicodeDecodeError) as exc:
        return ResultadoRendimiento(error=_mensaje_error_lectura(exc, ruta))
    except csv.Error:
        return ResultadoRendimiento(error=f"'{ruta.name}' no es un CSV válido.")


# --------------------------------------------------------------------------
# Anexo C — Colas RabbitMQ
# --------------------------------------------------------------------------
PATRON_NOMBRE_COLA = re.compile(r"[A-Za-z0-9_.\-]{1,100}")
PATRON_EDAD = re.compile(
    r"-|(?:\d+\s+(?:d[ií]as?|horas?|minutos?|segundos?)\s*)+", re.IGNORECASE)
PATRON_SECCION = re.compile(r"^==\s*PARTE\s*(\d+)\b", re.IGNORECASE)
PATRON_FILA_COLA = re.compile(
    r"^(?P<cola>\S+)\s+(?P<listos>\S+)\s+(?P<sin_confirmar>\S+)\s+"
    r"(?P<consumidores>\S+)(?:\s+(?P<edad>.+?))?\s*$")
PATRON_DLQ = re.compile(r"(^|[._-])dlq($|[._-])", re.IGNORECASE)
PATRON_CORTE = re.compile(r"Corte:\s*(\d{4}-\d{2}-\d{2} \d{2}:\d{2})\s*UTC")


@dataclass(frozen=True)
class Cola:
    nombre: str
    listos: int
    sin_confirmar: int
    consumidores: int
    edad_mas_antiguo: str
    es_dlq: bool


@dataclass
class ResultadoColas:
    leido: bool = False
    error: Optional[str] = None
    corte_colombia: Optional[datetime] = None
    total_colas: int = 0
    colas_trabajo: int = 0
    colas_dlq: int = 0
    bloqueadas: list = field(default_factory=list)
    dlq_sobre_umbral: list = field(default_factory=list)
    advertencias: list = field(default_factory=list)


def es_cola_dlq(nombre: str) -> bool:
    return PATRON_DLQ.search(nombre) is not None


def _colas_bloqueadas(colas: list) -> list:
    """Colas de trabajo con mensajes esperando y cero consumidores."""
    return [c for c in colas if not c.es_dlq and c.listos > 0 and c.consumidores == 0]


def _dlq_sobre_umbral(colas: list) -> list:
    """DLQ con MÁS de 100 mensajes (100 exactos no cuenta)."""
    return [c for c in colas if c.es_dlq and c.listos > UMBRAL_DLQ]


def _leer_corte(linea: str, numero: int, res: "ResultadoColas") -> None:
    m = PATRON_CORTE.search(linea)
    if m is None:
        return
    try:
        res.corte_colombia = a_hora_colombia(
            datetime.strptime(m.group(1), "%Y-%m-%d %H:%M"))
    except ValueError:
        res.advertencias.append(f"Línea {numero}: fecha de corte inválida; se ignora.")


def _analizar_lineas_colas(lineas: Iterable[str]) -> ResultadoColas:
    res = ResultadoColas()
    colas: list[Cola] = []
    en_tabla = False
    encontro_seccion = False
    en_cabecera = True  # antes de la primera sección "== PARTE n =="
    for n, cruda in enumerate(lineas, start=1):
        linea = cruda.strip()
        seccion = PATRON_SECCION.match(linea)
        if seccion:
            en_cabecera = False
            en_tabla = seccion.group(1) == "1"
            encontro_seccion |= en_tabla
            continue
        if (en_cabecera or en_tabla) and res.corte_colombia is None:
            _leer_corte(linea, n, res)
        if not en_tabla or not linea or linea.startswith("#"):
            continue
        fila = PATRON_FILA_COLA.match(linea)
        if fila is None:
            res.advertencias.append(f"Línea {n}: fila de colas no reconocida; ignorada.")
            continue
        if fila["cola"].lower() == "cola":  # encabezado de la tabla
            continue
        if not PATRON_NOMBRE_COLA.fullmatch(fila["cola"]):
            res.advertencias.append(
                f"Línea {n}: nombre de cola con formato no admitido; no se evaluó.")
            continue
        listos, sin_conf, consum = (_entero_no_negativo(fila[k]) for k in
                                    ("listos", "sin_confirmar", "consumidores"))
        if None in (listos, sin_conf, consum):
            res.advertencias.append(
                f"Línea {n}: valores no numéricos en mensajes o consumidores; "
                "la cola no se evaluó.")
            continue
        edad = fila["edad"] or "-"
        if not PATRON_EDAD.fullmatch(edad):
            edad = "no interpretable"
        colas.append(Cola(fila["cola"], listos, sin_conf, consum,
                          edad, es_cola_dlq(fila["cola"])))

    if not encontro_seccion:
        res.error = "No se encontró la tabla de colas (PARTE 1) en el archivo."
        return res
    if not colas:
        res.error = "La tabla de colas no tiene filas válidas."
        return res
    res.total_colas = len(colas)
    res.colas_dlq = sum(c.es_dlq for c in colas)
    res.colas_trabajo = res.total_colas - res.colas_dlq
    res.bloqueadas = _colas_bloqueadas(colas)
    res.dlq_sobre_umbral = _dlq_sobre_umbral(colas)
    res.leido = True
    return res


def analizar_colas(ruta) -> ResultadoColas:
    ruta = Path(ruta)
    try:
        with ruta.open("r", encoding="utf-8-sig") as archivo:
            return _analizar_lineas_colas(archivo)
    except (OSError, UnicodeDecodeError) as exc:
        return ResultadoColas(error=_mensaje_error_lectura(exc, ruta))


# --------------------------------------------------------------------------
# Informe (presentación separada del análisis)
# --------------------------------------------------------------------------
@dataclass
class Resultados:
    logs: ResultadoLogs
    rendimiento: ResultadoRendimiento
    colas: ResultadoColas


def analizar_anexos(ruta_a, ruta_b, ruta_c) -> Resultados:
    return Resultados(analizar_logs(ruta_a), analizar_rendimiento(ruta_b),
                      analizar_colas(ruta_c))


def _num(valor: float, decimales: int = 2, signo: bool = False) -> str:
    texto = f"{valor:+.{decimales}f}" if signo else f"{valor:.{decimales}f}"
    return texto.replace(".", ",")


def _fmt_colombia(momento: datetime) -> str:
    return momento.strftime("%Y-%m-%d %H:%M:%S") + " (hora de Colombia, UTC-5)"


_NOMBRE_CLASE = {"NORMAL": "NORMAL", "ADVERTENCIA": "ADVERTENCIA",
                 "CRITICO": "CRÍTICO", "SIN_DATOS": "SIN DATOS"}


def _fmt_momento_utc(momento: datetime) -> str:
    local = a_hora_colombia(momento)
    return (f"{momento:%Y-%m-%d %H:%M:%S} UTC "
            f"({local:%Y-%m-%d %H:%M:%S} hora de Colombia)")


def _fmt_duracion(duracion: timedelta) -> str:
    total = int(duracion.total_seconds())
    horas, resto = divmod(total, 3600)
    minutos, segundos = divmod(resto, 60)
    return f"{horas}:{minutos:02d}:{segundos:02d}" if horas else f"{minutos:02d}:{segundos:02d}"


def _seccion_memoria(res: Optional[ResultadoMemoria]) -> list:
    lineas = ["7. MEJORA — RIESGO DE AGOTAMIENTO DE MEMORIA"]
    if res is None:
        return lineas + ["  No disponible: el anexo A no se pudo leer."]
    if not res.mediciones:
        lineas.append("  Clasificación final: SIN DATOS (no hay mediciones válidas de memoria).")
    else:
        lineas.append(f"  Clasificación final: {_NOMBRE_CLASE[res.clasificacion_final]} "
                      f"(máximo observado: {res.consumo_maximo.porcentaje} %)")
        lineas.append(f"  Umbrales: advertencia desde {UMBRAL_MEMORIA_ADVERTENCIA} %, "
                      f"crítico desde {UMBRAL_MEMORIA_CRITICO} %.")
        lineas.append(f"  Mediciones válidas: {len(res.mediciones)}")
        lineas.append("  Mediciones observadas:")
        for med in res.mediciones[:MAX_MEDICIONES_MOSTRADAS]:
            lineas.append(f"    Línea {med.linea} | {med.porcentaje} % | "
                          f"{_NOMBRE_CLASE[med.clasificacion]}")
        resto = len(res.mediciones) - MAX_MEDICIONES_MOSTRADAS
        if resto > 0:
            lineas.append(f"    … y {resto} medición(es) más no mostradas "
                          f"(límite de {MAX_MEDICIONES_MOSTRADAS}).")
        lineas.append(f"  Consumo máximo: {res.consumo_maximo.porcentaje} % — "
                      f"{_fmt_momento_utc(res.consumo_maximo.momento_utc)}")
        for titulo, med, ausente in (
                (f"Primera advertencia ({UMBRAL_MEMORIA_ADVERTENCIA}-"
                 f"{UMBRAL_MEMORIA_CRITICO - 1} %)", res.primera_advertencia,
                 "no observada (ninguna medición en ese rango)"),
                (f"Primera alerta crítica ({UMBRAL_MEMORIA_CRITICO} % o más)",
                 res.primera_critica, "no observada (ninguna medición en ese rango)")):
            texto = (f"{_fmt_momento_utc(med.momento_utc)} — {med.porcentaje} %"
                     if med else ausente)
            lineas.append(f"  {titulo}: {texto}")
    if res.timestamp_oom:
        lineas.append(f"  Evento OOM explícito: {_fmt_momento_utc(res.timestamp_oom)}")
        lineas.append("  Anticipación observada respecto al OOM (mm:ss):")
        for titulo, med, antic in (
                ("Advertencia", res.primera_advertencia, res.anticipacion_advertencia),
                ("Alerta crítica", res.primera_critica, res.anticipacion_critica)):
            if antic is not None:
                texto = _fmt_duracion(antic)
            elif med is None:
                texto = "no calculable (no se observó esa categoría)"
            else:
                texto = "la primera medición no fue anterior al OOM"
            lineas.append(f"    {titulo}: {texto}")
    else:
        lineas.append("  Evento OOM explícito: no encontrado; no se calcula anticipación.")
    lineas += [f"  Aviso: {a}" for a in res.advertencias]
    lineas += [
        "  Limitaciones:",
        "    - Análisis retrospectivo sobre el extracto; no ejecuta acciones sobre "
        "infraestructura ni garantiza que el incidente pudiera evitarse.",
        "    - Solo conoce las mediciones presentes en el log; no hay datos entre ellas.",
        "    - No distingue entre servidores ni determina la causa del consumo de memoria.",
    ]
    return lineas


def _seccion_estado(r: Resultados) -> list:
    lineas = ["1. ESTADO DE LECTURA"]
    for etiqueta, res in (("Anexo A (logs)", r.logs),
                          ("Anexo B (rendimiento)", r.rendimiento),
                          ("Anexo C (colas)", r.colas)):
        estado = "LEÍDO" if res.leido else f"NO DISPONIBLE — {res.error}"
        lineas.append(f"  {etiqueta}: {estado}")
    return lineas


def _seccion_logs(res: ResultadoLogs) -> list:
    lineas = ["2. ANEXO A — LOGS"]
    if not res.leido:
        return lineas + [f"  No disponible: {res.error}"]
    lineas.append(f"  Eventos reconocidos: {res.total_eventos}")
    lineas.append("  Conteo por nivel (nivel tomado del campo del evento):")
    lineas += [f"    {nivel:<6}: {res.conteo_niveles[nivel]}" for nivel in NIVELES]
    lineas.append(f"  Líneas de encabezado o nota ignoradas: {res.lineas_comentario}")
    for a in res.anotaciones:
        lineas.append(
            f"  Anotación de mensajes repetidos (línea {a.linea}): resume "
            f"{a.mensajes_resumidos} mensajes. No se cuenta como evento ni se suma.")
        if a.errores_explicitos_en_ventana == 0:
            lineas.append("    Esos mensajes NO aparecen individualmente en el archivo "
                          "(0 eventos ERROR dentro de su ventana): el conteo de ERROR "
                          "incluye solo los eventos explícitos.")
        elif a.errores_explicitos_en_ventana:
            lineas.append(f"    Hay {a.errores_explicitos_en_ventana} evento(s) ERROR "
                          "individuales dentro de su ventana; ya están contados.")
        else:
            lineas.append("    No se pudo determinar si aparecen individualmente.")
    lineas.append("  Primer ERROR (orden cronológico):")
    if res.primer_error_colombia is not None:
        lineas.append(f"    {_fmt_colombia(res.primer_error_colombia)}")
        utc = res.primer_error_utc
        cambio = " — la fecha local es anterior a la UTC" \
            if res.primer_error_colombia.date() != utc.date() else ""
        lineas.append(f"    Equivale a {utc:%Y-%m-%d %H:%M:%S} UTC{cambio}.")
        if res.errores_sin_fecha:
            lineas.append(f"    Aviso: {res.errores_sin_fecha} evento(s) ERROR no tienen fecha "
                          "interpretable; este es el primero con fecha válida.")
    else:
        lineas.append(f"    No determinado. {res.motivo_sin_primer_error}")
    lineas += _lineas_pacientes(res)
    lineas += _lineas_privacidad_log(res)
    return lineas


def _lineas_pacientes(res: ResultadoLogs) -> list:
    # Líneas con datos de pacientes, reconstruidas con marcas de enmascaramiento.
    lineas = ["  Líneas con datos de pacientes (enmascaradas; los valores originales "
              "no se conservan):"]
    if not res.total_lineas_pacientes:
        return lineas + ["    ninguna"]
    for p in res.lineas_pacientes:
        lineas.append(f"    Línea {p.linea} — {p.marca_tiempo} {p.zona} {p.nivel} "
                      f"[{p.componente}]")
        lineas += [f"      {etiqueta}={MARCA_MASCARA}" for etiqueta in p.etiquetas]
    omitidas = res.total_lineas_pacientes - len(res.lineas_pacientes)
    if omitidas > 0:
        lineas.append(f"    … y {omitidas} línea(s) más no mostradas "
                      f"(límite de {MAX_LINEAS_PACIENTES}).")
    return lineas


def _lineas_privacidad_log(res: ResultadoLogs) -> list:
    if not res.campos_sensibles:
        return ["  Campos sensibles detectados en el log: ninguno."]
    detalle = ", ".join(f"{k}: {v}" for k, v in sorted(res.campos_sensibles.items()))
    return [
        f"  Campos sensibles detectados (solo conteos por etiqueta): {detalle}.",
        f"    Eventos que los contienen: {res.eventos_con_sensibles}.",
        "    Valores sin enmascarar en el anexo (no se reproducen): "
        f"datos personales o clínicos: {res.personales_sin_enmascarar}; "
        f"importes: {res.importes_sin_enmascarar}; "
        f"otros: {res.sensibles_sin_enmascarar - res.personales_sin_enmascarar - res.importes_sin_enmascarar}.",
    ]


def _seccion_bot(b: ResultadoBot) -> list:
    lineas = [f"  {b.bot}"]
    if b.promedio_referencia is not None:
        rango = f"{b.dias_referencia[0]} a {b.dias_referencia[-1]}"
        lineas.append(f"    Referencia: {rango} ({len(b.dias_referencia)} días con "
                      f"ejecuciones) — promedio {_num(b.promedio_referencia)} min")
    else:
        lineas.append("    Referencia: no disponible")
    if b.variacion_pct is not None:
        marca = "INCREMENTO RELEVANTE (> 50 %)" if b.incremento_relevante \
            else "sin incremento relevante"
        decimales = 4 if abs(b.variacion_pct - 50) < 0.005 else 2
        lineas.append(f"    Último día ({b.ultimo_dia}): {_num(b.duracion_ultimo_dia)} min "
                      f"— variación {_num(b.variacion_pct, decimales, signo=True)} % — {marca}")
    else:
        lineas.append(f"    Último día ({b.ultimo_dia}): {b.motivo_sin_variacion}")
    if b.dias_exito_inferior:
        lineas.append("    Éxito inferior al 100 %:")
        lineas += [f"      {d.fecha}: {d.ok} de {d.esperadas} ejecuciones OK "
                   f"({_num(d.porcentaje)} %), {d.error} con error"
                   for d in b.dias_exito_inferior]
    else:
        lineas.append("    Éxito inferior al 100 %: ninguno")
    if b.dias_sin_programacion:
        dias = ", ".join(map(str, b.dias_sin_programacion))
        lineas.append(f"    Sin ejecuciones programadas (no se evalúan como fallo): {dias}")
    lineas += [f"    Aviso: {a}" for a in b.advertencias]
    return lineas


def _seccion_rendimiento(res: ResultadoRendimiento) -> list:
    lineas = ["3. ANEXO B — RENDIMIENTO DE BOTS"]
    if not res.leido:
        return lineas + [f"  No disponible: {res.error}"]
    lineas.append(f"  Registros válidos: {res.registros_validos}. "
                  f"Excluidos: {res.registros_excluidos}.")
    alertas = [b.bot for b in res.bots if b.incremento_relevante]
    lineas.append("  Bots con incremento de duración relevante: "
                  + (", ".join(alertas) if alertas else "ninguno"))
    for bot in res.bots:
        lineas += _seccion_bot(bot)
    lineas += [f"  Aviso: {a}" for a in res.advertencias]
    return lineas


def _fmt_cola(c: Cola) -> str:
    return (f"    {c.nombre}: {c.listos} mensajes esperando, "
            f"{c.consumidores} consumidores, más antiguo: {c.edad_mas_antiguo}")


def _seccion_colas(res: ResultadoColas) -> list:
    lineas = ["4. ANEXO C — COLAS RABBITMQ"]
    if not res.leido:
        return lineas + [f"  No disponible: {res.error}"]
    corte = f"Corte del anexo: {_fmt_colombia(res.corte_colombia)}. " \
        if res.corte_colombia else ""
    lineas.append(f"  {corte}Colas: {res.total_colas} "
                  f"({res.colas_trabajo} de trabajo, {res.colas_dlq} DLQ).")
    lineas.append("  Colas de trabajo con mensajes esperando y 0 consumidores:")
    lineas += [_fmt_cola(c) for c in res.bloqueadas] or ["    ninguna"]
    lineas.append(f"  DLQ con más de {UMBRAL_DLQ} mensajes:")
    lineas += [_fmt_cola(c) for c in res.dlq_sobre_umbral] or ["    ninguna"]
    lineas.append("  Nota: cada mensaje de cola no equivale necesariamente a una "
                  "factura ni a una operación de negocio única.")
    lineas += [f"  Aviso: {a}" for a in res.advertencias]
    return lineas


def _seccion_limitaciones(r: Resultados) -> list:
    lineas = ["5. ADVERTENCIAS Y LIMITACIONES"]
    avisos = list(r.logs.advertencias) if r.logs.leido else []
    avisos += [
        "El anexo A es un extracto de una ejecución; los conteos describen ese "
        "extracto, no todos los días.",
        "Una duración estable no demuestra éxito: revise también la sección de éxito.",
        "Este informe describe datos; no establece causas.",
        "El enmascaramiento cubre las etiquetas y patrones definidos en el código; "
        "no se garantiza que cubra formatos que no aparecen en el anexo.",
    ]
    return lineas + [f"  - {a}" for a in avisos]


def construir_informe(r: Resultados, ahora: Optional[datetime] = None) -> str:
    ahora = ahora or datetime.now(ZONA_COLOMBIA)
    partes = [
        ["ANÁLISIS DE ANEXOS — RPA OPERATIONS ANALYST",
         f"Generado: {ahora:%Y-%m-%d %H:%M:%S} (hora de Colombia, UTC-5)", ""],
        _seccion_estado(r), [""], _seccion_logs(r.logs), [""],
        _seccion_rendimiento(r.rendimiento), [""], _seccion_colas(r.colas), [""],
        _seccion_limitaciones(r), [""],
        ["6. NOTA DE PRIVACIDAD",
         "  El analizador está diseñado para copias autorizadas y previamente "
         "anonimizadas de los anexos.",
         "  Antes de procesarlas, revise también los identificadores técnicos de "
         "componentes, bots y colas.",
         "  La detección y el enmascaramiento se limitan a los formatos y patrones "
         "que reconoce el analizador."],
        [""], _seccion_memoria(r.logs.memoria if r.logs.leido else None),
    ]
    return "\n".join(linea for bloque in partes for linea in bloque) + "\n"


def generar_informe(resultados: Resultados, ruta_salida,
                    ahora: Optional[datetime] = None) -> Path:
    ruta = Path(ruta_salida)
    ruta.write_text(construir_informe(resultados, ahora), encoding="utf-8")
    return ruta


# --------------------------------------------------------------------------
# Programa principal
# --------------------------------------------------------------------------
def salida_coincide_con_entrada(salida, entradas) -> bool:
    """True si 'salida' apunta a alguno de los anexos (misma ruta, enlace
    simbólico o enlace duro)."""
    salida = Path(salida)
    destino = salida.resolve()
    for entrada in map(Path, entradas):
        if destino == entrada.resolve():
            return True
        try:
            if salida.exists() and entrada.exists() and salida.samefile(entrada):
                return True
        except OSError:
            return True  # ante la duda, no escribir
    return False


def _leer_argumentos(argv) -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Analiza los anexos A, B y C.")
    p.add_argument("--anexos", default="anexos",
                   help="carpeta con anexo_a.log, anexo_b.csv y anexo_c.txt")
    p.add_argument("--salida", default="SALIDA.txt", help="archivo de informe")
    return p.parse_args(argv)


def main(argv=None) -> int:
    """Devuelve 0 si todo se leyó, 1 si algún anexo falló, 2 si no se pudo escribir."""
    args = _leer_argumentos(argv)
    carpeta = Path(args.anexos)
    entradas = (carpeta / ARCHIVO_A, carpeta / ARCHIVO_B, carpeta / ARCHIVO_C)
    if salida_coincide_con_entrada(args.salida, entradas):
        print("ERROR: la ruta de salida coincide con un anexo de entrada; "
              "no se escribió nada.", file=sys.stderr)
        return 2
    resultados = analizar_anexos(*entradas)
    ahora = datetime.now(ZONA_COLOMBIA)
    try:
        generar_informe(resultados, args.salida, ahora)
    except OSError:
        print(f"ERROR: no se pudo escribir el informe en '{args.salida}'.",
              file=sys.stderr)
        return 2
    todos_ok = True
    for etiqueta, res in (("A", resultados.logs), ("B", resultados.rendimiento),
                          ("C", resultados.colas)):
        todos_ok &= res.leido
        print(f"Anexo {etiqueta}: {'leído' if res.leido else res.error}")
    print(f"Informe generado en '{args.salida}'.\n")
    print(construir_informe(resultados, ahora), end="")
    return 0 if todos_ok else 1


if __name__ == "__main__":
    sys.exit(main())