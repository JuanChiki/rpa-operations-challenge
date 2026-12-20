"""Pruebas del analizador. Solo datos FICTICIOS; nada proviene de los anexos."""
import sys
import tempfile
import unittest
from datetime import date, datetime
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import analizador as an  # noqa: E402

# Marcadores neutros (no parecen datos reales) que NUNCA deben aparecer en salidas ni errores.
NOMBRE_FICTICIO = "MARCA-NOMBRE-A1"
PACIENTE_FICTICIO = "MARCA-PACIENTE-B2"
DX_FICTICIO = "MARCA-DX-C3"
CORREO_FICTICIO = "marca-correo-d4@ejemplo.invalid"
SECRETOS = (NOMBRE_FICTICIO, PACIENTE_FICTICIO, DX_FICTICIO, CORREO_FICTICIO)


def evento(nivel, mensaje="mensaje de prueba", hora="02:31:14",
           fecha="2026-10-17", comp="worker-1"):
    return f"{fecha} {hora} UTC {nivel:<5} [{comp}] {mensaje}"


def analizar_texto_log(lineas):
    return an._analizar_lineas_log(lineas)


class PruebasLogs(unittest.TestCase):
    def test_conteo_correcto_de_cada_nivel(self):
        lineas = [evento("DEBUG"), evento("INFO"), evento("INFO"),
                  evento("WARN"), evento("ERROR"), evento("FATAL")]
        r = analizar_texto_log(lineas)
        self.assertEqual(r.conteo_niveles,
                         {"DEBUG": 1, "INFO": 2, "WARN": 1, "ERROR": 1, "FATAL": 1})
        self.assertEqual(r.total_eventos, 6)

    def test_niveles_con_cero_aparecen(self):
        r = analizar_texto_log([evento("INFO")])
        self.assertEqual(set(r.conteo_niveles), set(an.NIVELES))
        self.assertEqual(r.conteo_niveles["FATAL"], 0)

    def test_error_dentro_de_mensaje_info_no_cuenta(self):
        r = analizar_texto_log([evento("INFO", "se registró ERROR y FATAL en texto")])
        self.assertEqual(r.conteo_niveles["ERROR"], 0)
        self.assertEqual(r.conteo_niveles["FATAL"], 0)
        self.assertEqual(r.conteo_niveles["INFO"], 1)

    def test_vacias_y_comentarios_no_son_eventos(self):
        r = analizar_texto_log(["", "   ", "# comentario", "####", evento("INFO")])
        self.assertEqual(r.total_eventos, 1)
        self.assertEqual(r.lineas_comentario, 2)

    def test_nivel_desconocido_y_linea_mal_formada(self):
        r = analizar_texto_log([evento("TRACE"), "esto no es un evento", evento("INFO")])
        self.assertEqual(r.conteo_niveles["INFO"], 1)
        self.assertEqual(sum(r.conteo_niveles.values()), 1)
        self.assertEqual(r.total_eventos, 2)  # INFO + nivel desconocido
        texto = " ".join(r.advertencias)
        self.assertIn("nivel no reconocido", texto)
        self.assertIn("formato no reconocido", texto)
        self.assertNotIn("esto no es un evento", texto)

    def test_primer_error_y_conversion_a_colombia(self):
        r = analizar_texto_log([evento("INFO", hora="15:00:00"),
                                evento("ERROR", hora="15:30:10")])
        self.assertEqual(r.primer_error_utc, datetime(2026, 10, 17, 15, 30, 10))
        self.assertEqual(r.primer_error_colombia.replace(tzinfo=None),
                         datetime(2026, 10, 17, 10, 30, 10))

    def test_cambio_de_fecha_al_convertir(self):
        r = analizar_texto_log([evento("ERROR", hora="02:31:14")])
        self.assertEqual(r.primer_error_colombia.replace(tzinfo=None),
                         datetime(2026, 10, 16, 21, 31, 14))

    def test_primer_error_por_orden_cronologico_no_por_posicion(self):
        r = analizar_texto_log([evento("ERROR", hora="10:00:00"),
                                evento("ERROR", hora="09:00:00")])
        self.assertEqual(r.primer_error_utc.hour, 9)
        self.assertTrue(any("orden cronológico" in a for a in r.advertencias))

    def test_sin_errores_explica_el_motivo(self):
        r = analizar_texto_log([evento("INFO")])
        self.assertIsNone(r.primer_error_colombia)
        self.assertIn("No hay eventos ERROR", r.motivo_sin_primer_error)

    def test_error_con_fecha_invalida_no_se_inventa(self):
        r = analizar_texto_log([evento("ERROR", fecha="2026-13-45"), evento("INFO")])
        self.assertIsNone(r.primer_error_utc)
        self.assertIn("no se pudo interpretar", r.motivo_sin_primer_error)

    def test_enmascaramiento_de_tipos_sensibles(self):
        texto = (f'paciente_id={PACIENTE_FICTICIO} nombre="{NOMBRE_FICTICIO}" '
                 f"dx={DX_FICTICIO} valor 987654321 contacto {CORREO_FICTICIO}")
        enmascarado = an.enmascarar_datos(texto)
        for secreto in SECRETOS + ("987654321",):
            self.assertNotIn(secreto, enmascarado)
        self.assertIn(an.MARCA_MASCARA, enmascarado)

    def test_detecta_sensibles_sin_devolver_valores(self):
        linea = evento("DEBUG", f"paciente_id={PACIENTE_FICTICIO} dx=[REDACTADO]")
        r = analizar_texto_log([linea])
        self.assertEqual(r.campos_sensibles, {"paciente_id": 1, "dx": 1})
        self.assertEqual(r.sensibles_sin_enmascarar, 1)  # solo paciente_id

    def test_resultado_e_informe_no_revelan_valores_ficticios(self):
        linea = evento("DEBUG", f'paciente_id={PACIENTE_FICTICIO} '
                                f'nombre="{NOMBRE_FICTICIO}" dx={DX_FICTICIO}')
        r = analizar_texto_log([linea, "basura " + NOMBRE_FICTICIO])
        resultados = an.Resultados(r, an.ResultadoRendimiento(error="x"),
                                   an.ResultadoColas(error="x"))
        volcado = repr(r) + an.construir_informe(resultados)
        for secreto in SECRETOS:
            self.assertNotIn(secreto, volcado)

    def test_anotacion_de_187_no_se_cuenta_dos_veces(self):
        lineas = [
            evento("ERROR", "timeout", hora="02:34:30"),
            '      [... 187 lineas identicas de "timeout"',
            "          entre 02:34:30 y 03:02:11 ...]",
            evento("ERROR", "timeout", hora="03:02:11"),
        ]
        r = analizar_texto_log(lineas)
        self.assertEqual(r.conteo_niveles["ERROR"], 2)
        self.assertEqual(r.total_eventos, 2)
        self.assertEqual(r.anotaciones[0].mensajes_resumidos, 187)
        self.assertEqual(r.anotaciones[0].errores_explicitos_en_ventana, 0)
        self.assertEqual(r.advertencias, [])  # la anotación no es línea mal formada

    def test_anotacion_con_eventos_individuales_en_la_ventana(self):
        lineas = [
            evento("ERROR", hora="02:34:30"),
            "[... 3 lineas identicas entre 02:34:30 y 02:36:00 ...]",
            evento("ERROR", hora="02:35:00"),
        ]
        r = analizar_texto_log(lineas)
        self.assertEqual(r.anotaciones[0].errores_explicitos_en_ventana, 1)
        self.assertEqual(r.conteo_niveles["ERROR"], 2)

    def test_archivo_vacio_o_solo_comentarios(self):
        r = analizar_texto_log(["", "# solo nota"])
        self.assertFalse(r.leido)
        self.assertIn("no contiene eventos", r.error)


def csv_texto(filas, comentarios=True):
    encabezado = ("bot,cliente,nivel_servicio,schedule_esperado,fecha,"
                  "ejecuciones_esperadas,ejecuciones_ok,ejecuciones_error,"
                  "tasa_exito,duracion_promedio_min")
    cuerpo = []
    for bot, fecha, esp, ok, err, dur in filas:
        tasa = f"{round(100 * ok / esp)}%" if esp else "0%"
        cuerpo.append(f"{bot},Cliente X,Std,diario,{fecha},{esp},{ok},{err},{tasa},{dur}")
    previo = ["# comentario", "", ] if comentarios else []
    return previo + [encabezado] + cuerpo


def filas_bot(duraciones, bot="bot_x", esperadas=1):
    return [(bot, f"2026-10-{13 + i}", esperadas, esperadas, 0, d)
            for i, d in enumerate(duraciones)]


def analizar_csv(filas, **kw):
    return an._analizar_lineas_rendimiento(csv_texto(filas, **kw))


class PruebasRendimiento(unittest.TestCase):
    def test_promedio_de_los_tres_primeros_dias(self):
        r = analizar_csv(filas_bot([10, 20, 30, 999]))
        self.assertAlmostEqual(r.bots[0].promedio_referencia, 20.0)
        self.assertEqual(len(r.bots[0].dias_referencia), 3)

    def test_referencia_se_ordena_por_fecha_no_por_fila(self):
        filas = list(reversed(filas_bot([10, 20, 30, 999])))
        r = analizar_csv(filas)
        self.assertAlmostEqual(r.bots[0].promedio_referencia, 20.0)

    def test_referencia_omite_dias_sin_ejecuciones(self):
        filas = [("b", "2026-10-13", 1, 1, 0, 10), ("b", "2026-10-14", 0, 0, 0, 0),
                 ("b", "2026-10-15", 1, 1, 0, 20), ("b", "2026-10-16", 1, 1, 0, 30),
                 ("b", "2026-10-17", 1, 1, 0, 40)]
        r = analizar_csv(filas)
        self.assertAlmostEqual(r.bots[0].promedio_referencia, 20.0)  # 10, 20, 30
        self.assertEqual(r.bots[0].dias_sin_programacion, [date(2026, 10, 14)])

    def test_variacion_porcentual_correcta(self):
        self.assertEqual(an.calcular_variacion(44, 22), Fraction(100))
        r = analizar_csv(filas_bot([22, 22, 22, 33]))
        self.assertAlmostEqual(r.bots[0].variacion_pct, 50.0)

    def test_exactamente_50_por_ciento_no_activa_alerta(self):
        r = analizar_csv(filas_bot([10, 10, 10, 15]))
        self.assertAlmostEqual(r.bots[0].variacion_pct, 50.0)
        self.assertFalse(r.bots[0].incremento_relevante)
        self.assertFalse(an.es_incremento_relevante(an.calcular_variacion(15, 10)))

    def test_mas_de_50_por_ciento_si_activa_alerta(self):
        r = analizar_csv(filas_bot([10, 10, 10, 16]))
        self.assertTrue(r.bots[0].incremento_relevante)
        self.assertTrue(an.es_incremento_relevante(an.calcular_variacion("15.01", 10)))

    def test_50_exacto_con_promedio_no_entero(self):
        # promedio = 10 / 3 exacto; 5 / (10/3) = 1.5 -> exactamente 50 %.
        r = analizar_csv(filas_bot([3, 3, 4, 5]))
        self.assertFalse(r.bots[0].incremento_relevante)

    def test_dia_sin_ejecuciones_no_es_fallo(self):
        filas = filas_bot([5, 5, 5]) + [("bot_x", "2026-10-16", 0, 0, 0, 0)]
        r = analizar_csv(filas)
        self.assertEqual(r.bots[0].dias_exito_inferior, [])
        self.assertEqual(r.bots[0].dias_sin_programacion, [date(2026, 10, 16)])

    def test_dia_con_fallo_se_detecta(self):
        filas = filas_bot([5, 5, 5]) + [("bot_x", "2026-10-16", 4, 3, 1, 6)]
        d = analizar_csv(filas).bots[0].dias_exito_inferior[0]
        self.assertEqual((d.esperadas, d.ok, d.error), (4, 3, 1))
        self.assertAlmostEqual(d.porcentaje, 75.0)

    def test_ultimo_dia_sin_ejecuciones_no_se_compara(self):
        filas = filas_bot([5, 5, 5]) + [("bot_x", "2026-10-16", 0, 0, 0, 0)]
        b = analizar_csv(filas).bots[0]
        self.assertIsNone(b.variacion_pct)
        self.assertIn("no tenía ejecuciones", b.motivo_sin_variacion)

    def test_promedio_cero_no_calcula_variacion(self):
        b = analizar_csv(filas_bot([0, 0, 0, 7])).bots[0]
        self.assertIsNone(b.variacion_pct)
        self.assertFalse(b.incremento_relevante)
        self.assertIn("0", b.motivo_sin_variacion)
        self.assertIsNone(an.calcular_variacion(5, 0))

    def test_datos_faltantes_se_excluyen_sin_inventar(self):
        lineas = csv_texto(filas_bot([5, 5, 5, 5]))
        lineas.append("bot_x,C,S,d,2026-10-17,1,1,0,100%,")  # duración vacía
        r = an._analizar_lineas_rendimiento(lineas)
        self.assertEqual(r.registros_excluidos, 1)
        self.assertEqual(r.registros_validos, 4)
        self.assertTrue(any("duracion_promedio_min" in a for a in r.advertencias))

    def test_duracion_invalida_y_fecha_invalida(self):
        lineas = csv_texto(filas_bot([5, 5, 5]))
        lineas += ["bot_x,C,S,d,2026-10-20,1,1,0,100%,abc",
                   "bot_x,C,S,d,no-fecha,1,1,0,100%,5",
                   "bot_x,C,S,d,2026-10-21,1,1,0,100%,-3"]
        r = an._analizar_lineas_rendimiento(lineas)
        self.assertEqual(r.registros_excluidos, 3)
        self.assertEqual(r.registros_validos, 3)

    def test_fila_con_columnas_de_mas_o_de_menos(self):
        lineas = csv_texto(filas_bot([5, 5, 5])) + ["bot_x,2026-10-20,1"]
        r = an._analizar_lineas_rendimiento(lineas)
        self.assertEqual(r.registros_excluidos, 1)

    def test_columnas_requeridas_ausentes_y_archivo_vacio(self):
        r = an._analizar_lineas_rendimiento(["a,b,c", "1,2,3"])
        self.assertFalse(r.leido)
        self.assertIn("Faltan columnas", r.error)
        self.assertFalse(an._analizar_lineas_rendimiento(["# solo nota", ""]).leido)

    def test_duplicados_se_advierten(self):
        filas = filas_bot([5, 5, 5]) + [("bot_x", "2026-10-13", 1, 1, 0, 99)]
        r = analizar_csv(filas)
        self.assertEqual(r.registros_excluidos, 1)
        self.assertAlmostEqual(r.bots[0].promedio_referencia, 5.0)


def colas_texto(filas):
    cab = ["# Corte: 2026-10-19 12:20 UTC", "== PARTE 1 · ESTADO DE COLAS ==",
           "cola mensajes_listos sin_confirmar consumidores edad_mensaje_mas_antiguo"]
    cuerpo = [f"{n}  {listos}  0  {cons}  1 hora 2 minutos" for n, listos, cons in filas]
    return cab + cuerpo + ["", "== PARTE 2 · OTRA COSA ==", "dato.dlq 999 0 0 x"]


class PruebasColas(unittest.TestCase):
    def test_cola_con_mensajes_y_cero_consumidores_se_detecta(self):
        r = an._analizar_lineas_colas(colas_texto([("q.trabajo", 5, 0)]))
        self.assertEqual([c.nombre for c in r.bloqueadas], ["q.trabajo"])

    def test_cola_vacia_sin_consumidores_no_es_bloqueo(self):
        r = an._analizar_lineas_colas(colas_texto([("q.trabajo", 0, 0)]))
        self.assertEqual(r.bloqueadas, [])

    def test_cola_con_consumidores_no_es_bloqueo(self):
        r = an._analizar_lineas_colas(colas_texto([("q.trabajo", 50, 1)]))
        self.assertEqual(r.bloqueadas, [])

    def test_dlq_100_no_supera_y_101_si(self):
        r = an._analizar_lineas_colas(colas_texto(
            [("q.a.dlq", 100, 0), ("q.b.dlq", 101, 0)]))
        self.assertEqual([c.nombre for c in r.dlq_sobre_umbral], ["q.b.dlq"])

    def test_dlq_sin_consumidores_no_se_marca_como_bloqueada(self):
        r = an._analizar_lineas_colas(colas_texto([("q.a.dlq", 500, 0)]))
        self.assertEqual(r.bloqueadas, [])
        self.assertEqual(len(r.dlq_sobre_umbral), 1)

    def test_no_confunde_dlq_con_nombres_parecidos(self):
        self.assertTrue(an.es_cola_dlq("q.x.dlq"))
        self.assertFalse(an.es_cola_dlq("q.dlqueue.trabajo"))

    def test_valores_no_numericos_se_gestionan(self):
        r = an._analizar_lineas_colas(colas_texto(
            [("q.mala", "muchos", 0), ("q.buena", 3, 0)]))
        self.assertEqual([c.nombre for c in r.bloqueadas], ["q.buena"])
        self.assertTrue(any("no numéricos" in a for a in r.advertencias))

    def test_solo_se_lee_la_parte_1(self):
        r = an._analizar_lineas_colas(colas_texto([("q.trabajo", 5, 1)]))
        self.assertEqual(r.dlq_sobre_umbral, [])  # 'dato.dlq' está en la PARTE 2

    def test_sin_tabla_de_colas(self):
        r = an._analizar_lineas_colas(["nada util"])
        self.assertFalse(r.leido)
        self.assertIn("PARTE 1", r.error)

    def test_corte_convertido_a_colombia(self):
        r = an._analizar_lineas_colas(colas_texto([("q.trabajo", 1, 1)]))
        self.assertEqual(r.corte_colombia.replace(tzinfo=None),
                         datetime(2026, 10, 19, 7, 20))


class PruebasIntegracion(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def _escribir_anexos(self, con_c=True):
        log = [evento("INFO"), evento("DEBUG", f'paciente_id={PACIENTE_FICTICIO} '
                                               f'nombre="{NOMBRE_FICTICIO}" dx={DX_FICTICIO}'),
               evento("ERROR", hora="02:31:14")]
        (self.dir / an.ARCHIVO_A).write_text("\n".join(log), encoding="utf-8")
        (self.dir / an.ARCHIVO_B).write_text(
            "\n".join(csv_texto(filas_bot([22, 22, 22, 44]))), encoding="utf-8")
        if con_c:
            (self.dir / an.ARCHIVO_C).write_text(
                "\n".join(colas_texto([("q.trabajo", 5, 0), ("q.x.dlq", 101, 0)])),
                encoding="utf-8")

    def test_genera_salida_sin_valores_sensibles(self):
        self._escribir_anexos()
        salida = self.dir / "SALIDA.txt"
        codigo = an.main(["--anexos", str(self.dir), "--salida", str(salida)])
        self.assertEqual(codigo, 0)
        texto = salida.read_text(encoding="utf-8")
        self.assertIn("2026-10-16 21:31:14", texto)
        self.assertIn("INCREMENTO RELEVANTE", texto)
        self.assertIn("q.trabajo", texto)
        for secreto in SECRETOS:
            self.assertNotIn(secreto, texto)

    def test_anexo_ausente_da_mensaje_claro_y_seguro(self):
        self._escribir_anexos(con_c=False)
        salida = self.dir / "SALIDA.txt"
        codigo = an.main(["--anexos", str(self.dir), "--salida", str(salida)])
        self.assertEqual(codigo, 1)
        texto = salida.read_text(encoding="utf-8")
        self.assertIn("No se encontró el archivo 'anexo_c.txt'", texto)
        self.assertIn("Anexo A (logs): LEÍDO", texto)

    def test_archivo_con_codificacion_invalida(self):
        (self.dir / an.ARCHIVO_A).write_bytes(b"\xff\xfe\x00 datos no utf8 \x80\x81")
        r = an.analizar_logs(self.dir / an.ARCHIVO_A)
        self.assertFalse(r.leido)
        self.assertIn("UTF-8", r.error)

    def test_ruta_que_es_carpeta(self):
        r = an.analizar_logs(self.dir)
        self.assertFalse(r.leido)
        self.assertIn("carpeta", r.error)

    def test_archivos_vacios(self):
        for nombre, funcion in ((an.ARCHIVO_A, an.analizar_logs),
                                (an.ARCHIVO_B, an.analizar_rendimiento),
                                (an.ARCHIVO_C, an.analizar_colas)):
            (self.dir / nombre).write_text("", encoding="utf-8")
            self.assertFalse(funcion(self.dir / nombre).leido, nombre)

    def test_salida_en_ruta_imposible_devuelve_2(self):
        self._escribir_anexos()
        codigo = an.main(["--anexos", str(self.dir),
                          "--salida", str(self.dir / "no_existe" / "S.txt")])
        self.assertEqual(codigo, 2)

    def test_funciones_devuelven_datos_verificables_sin_imprimir(self):
        self._escribir_anexos()
        r = an.analizar_anexos(self.dir / an.ARCHIVO_A, self.dir / an.ARCHIVO_B,
                               self.dir / an.ARCHIVO_C)
        self.assertEqual(r.logs.conteo_niveles["ERROR"], 1)
        self.assertTrue(r.rendimiento.bots[0].incremento_relevante)
        self.assertEqual(r.colas.dlq_sobre_umbral[0].listos, 101)

    def test_anexos_originales_no_se_modifican(self):
        self._escribir_anexos()
        antes = {p.name: p.read_bytes() for p in self.dir.iterdir()}
        an.main(["--anexos", str(self.dir), "--salida", str(self.dir / "SALIDA.txt")])
        for nombre, contenido in antes.items():
            self.assertEqual((self.dir / nombre).read_bytes(), contenido)


class PruebasCorrecciones(unittest.TestCase):
    """Pruebas de los hallazgos de la revisión (H01-H14)."""

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        (self.dir / an.ARCHIVO_A).write_text(evento("ERROR"), encoding="utf-8")
        (self.dir / an.ARCHIVO_B).write_text(
            "\n".join(csv_texto(filas_bot([5, 5, 5, 5]))), encoding="utf-8")
        (self.dir / an.ARCHIVO_C).write_text(
            "\n".join(colas_texto([("q.t", 1, 0)])), encoding="utf-8")

    def _ejecutar(self, salida):
        return an.main(["--anexos", str(self.dir), "--salida", str(salida)])

    # H01 ---------------------------------------------------------------
    def test_h01_salida_igual_a_un_anexo_no_lo_sobrescribe(self):
        entrada = self.dir / an.ARCHIVO_A
        antes = entrada.read_bytes()
        self.assertEqual(self._ejecutar(entrada), 2)
        self.assertEqual(entrada.read_bytes(), antes)

    def test_h01_salida_con_ruta_alternativa_al_mismo_archivo(self):
        entrada = self.dir / an.ARCHIVO_B
        antes = entrada.read_bytes()
        alias = self.dir / "." / ".." / self.dir.name / an.ARCHIVO_B
        self.assertEqual(self._ejecutar(alias), 2)
        self.assertEqual(entrada.read_bytes(), antes)

    def test_h01_enlace_simbolico_a_un_anexo(self):
        entrada = self.dir / an.ARCHIVO_C
        antes = entrada.read_bytes()
        enlace = self.dir / "enlace.txt"
        try:
            enlace.symlink_to(entrada)
        except (OSError, NotImplementedError):
            self.skipTest("El sistema no permite enlaces simbólicos")
        self.assertEqual(self._ejecutar(enlace), 2)
        self.assertEqual(entrada.read_bytes(), antes)

    def test_h01_enlace_duro_a_un_anexo(self):
        entrada = self.dir / an.ARCHIVO_A
        antes = entrada.read_bytes()
        enlace = self.dir / "duro.txt"
        try:
            enlace.hardlink_to(entrada)
        except (OSError, NotImplementedError):
            self.skipTest("El sistema no permite enlaces duros")
        self.assertEqual(self._ejecutar(enlace), 2)
        self.assertEqual(entrada.read_bytes(), antes)

    # H02 ---------------------------------------------------------------
    def test_h02_nombre_de_bot_con_formato_no_admitido_no_llega_al_informe(self):
        lineas = csv_texto(filas_bot([5, 5, 5]))
        lineas.append(f"{CORREO_FICTICIO},C,S,d,2026-10-20,1,1,0,100%,5")
        r = an._analizar_lineas_rendimiento(lineas)
        self.assertEqual(r.registros_excluidos, 1)
        resultados = an.Resultados(an.ResultadoLogs(error="x"), r,
                                   an.ResultadoColas(error="x"))
        self.assertNotIn(CORREO_FICTICIO, an.construir_informe(resultados))
        self.assertNotIn(CORREO_FICTICIO, repr(r))

    def test_h02_nombre_de_cola_y_edad_no_reproducen_texto_arbitrario(self):
        lineas = colas_texto([("q.buena", 3, 0)])
        lineas.insert(3, f"{NOMBRE_FICTICIO}/x 4 0 0 1 hora")          # nombre raro
        lineas.insert(3, f"q.edad 4 0 0 {PACIENTE_FICTICIO} extra")     # edad rara
        r = an._analizar_lineas_colas(lineas)
        resultados = an.Resultados(an.ResultadoLogs(error="x"),
                                   an.ResultadoRendimiento(error="x"), r)
        informe = an.construir_informe(resultados)
        for secreto in (NOMBRE_FICTICIO, PACIENTE_FICTICIO):
            self.assertNotIn(secreto, informe)
        self.assertIn("no interpretable", informe)

    # H03 / H04 ----------------------------------------------------------
    def test_h03_valor_entre_comillas_simples(self):
        texto = f"nombre='{NOMBRE_FICTICIO}' dx={DX_FICTICIO}"
        self.assertNotIn(NOMBRE_FICTICIO, an.enmascarar_datos(texto))

    def test_h04_correo_etiquetado_se_cuenta_una_vez(self):
        self.assertEqual(
            an.buscar_campos_sensibles(f"correo={CORREO_FICTICIO}"),
            [("correo", False)])

    # H05 / H11 ----------------------------------------------------------
    def test_h05_fecha_de_corte_imposible_no_interrumpe(self):
        lineas = ["# Corte: 2026-02-30 10:00 UTC"] + colas_texto([("q.t", 1, 0)])[1:]
        r = an._analizar_lineas_colas(lineas)
        self.assertTrue(r.leido)
        self.assertIsNone(r.corte_colombia)
        self.assertTrue(any("fecha de corte inválida" in a for a in r.advertencias))

    def test_h11_corte_de_otra_seccion_se_ignora(self):
        lineas = ["== PARTE 1 ==", "q.t 1 0 0 1 hora", "== PARTE 2 ==",
                  "Corte: 2026-10-11 10:00 UTC"]
        self.assertIsNone(an._analizar_lineas_colas(lineas).corte_colombia)

    # H06 / H07 / H14 ----------------------------------------------------
    def test_h06_hora_invalida_en_anotacion_no_interrumpe(self):
        r = analizar_texto_log([evento("INFO"),
                                "[... 1 lineas entre 25:00:00 y 12:00:00 ...]",
                                evento("ERROR")])
        self.assertEqual(r.conteo_niveles["ERROR"], 1)
        self.assertIsNone(r.anotaciones[0].errores_explicitos_en_ventana)

    def test_h07_anotacion_sin_cerrar_no_oculta_eventos(self):
        r = analizar_texto_log([evento("INFO"),
                                '[... 5 lineas identicas de "x"',
                                evento("ERROR"), evento("FATAL")])
        self.assertEqual(r.conteo_niveles["INFO"], 1)
        self.assertEqual(r.conteo_niveles["ERROR"], 1)
        self.assertEqual(r.conteo_niveles["FATAL"], 1)
        self.assertTrue(any("cierre claro" in a for a in r.advertencias))

    def test_h14_error_sin_fecha_se_avisa_en_el_informe(self):
        r = analizar_texto_log([evento("ERROR", fecha="2026-13-45"), evento("ERROR")])
        informe = an.construir_informe(an.Resultados(
            r, an.ResultadoRendimiento(error="x"), an.ResultadoColas(error="x")))
        self.assertIn("no tienen fecha interpretable", informe)

    # H09 / H10 / H12 / H13 ------------------------------------------------
    def test_h09_esperadas_cero_con_ejecuciones_se_advierte(self):
        filas = filas_bot([5, 5, 5]) + [("bot_x", "2026-10-16", 0, 1, 0, 5)]
        b = analizar_csv(filas).bots[0]
        self.assertTrue(any("inconsistente" in a for a in b.advertencias))

    def test_h09_esperadas_sin_resultado_registrado(self):
        filas = filas_bot([5, 5, 5]) + [("bot_x", "2026-10-16", 2, 1, 0, 5)]
        b = analizar_csv(filas).bots[0]
        self.assertTrue(any("sin resultado registrado" in a for a in b.advertencias))

    def test_h09_tasa_invalida_se_advierte(self):
        lineas = csv_texto(filas_bot([5, 5, 5]))
        lineas.append("bot_x,C,S,d,2026-10-16,1,1,0,abc,5")
        b = an._analizar_lineas_rendimiento(lineas).bots[0]
        self.assertTrue(any("tasa_exito" in a for a in b.advertencias))

    def test_h10_encabezado_con_columna_repetida(self):
        lineas = ["bot,fecha,ejecuciones_esperadas,ejecuciones_ok,ejecuciones_error,"
                  "tasa_exito,duracion_promedio_min,duracion_promedio_min",
                  "b,2026-10-13,1,1,0,100%,10,99"]
        r = an._analizar_lineas_rendimiento(lineas)
        self.assertFalse(r.leido)
        self.assertIn("repetidas", r.error)

    def test_h12_cerca_del_umbral_muestra_mas_decimales(self):
        r = analizar_csv(filas_bot([10, 10, 10, "15.0001"]))
        informe = an.construir_informe(an.Resultados(
            an.ResultadoLogs(error="x"), r, an.ResultadoColas(error="x")))
        self.assertIn("+50,0010 %", informe)
        self.assertIn("INCREMENTO RELEVANTE", informe)

    def test_h13_duracion_no_representable_se_excluye(self):
        lineas = csv_texto(filas_bot([5, 5, 5]))
        lineas.append("bot_x,C,S,d,2026-10-16,1,1,0,100%," + "9" * 400)
        r = an._analizar_lineas_rendimiento(lineas)
        self.assertEqual(r.registros_excluidos, 1)
        self.assertTrue(r.leido)


class PruebasLineasEnmascaradas(unittest.TestCase):
    """El informe debe mostrar las líneas con datos de pacientes ya enmascaradas."""

    def _informe(self, lineas):
        r = analizar_texto_log(lineas)
        informe = an.construir_informe(an.Resultados(
            r, an.ResultadoRendimiento(error="x"), an.ResultadoColas(error="x")))
        return r, informe

    def test_linea_de_paciente_se_muestra_enmascarada(self):
        linea = evento("DEBUG", f"paciente_id={PACIENTE_FICTICIO} "
                                f'nombre="{NOMBRE_FICTICIO}" dx={DX_FICTICIO}',
                       hora="10:00:00", fecha="2026-01-01")
        r, informe = self._informe([linea])
        self.assertIn("Línea 1 — 2026-01-01 10:00:00 UTC DEBUG [worker-1]", informe)
        for etiqueta in ("paciente_id", "nombre", "dx"):
            self.assertIn(f"{etiqueta}={an.MARCA_MASCARA}", informe)
        for secreto in SECRETOS:
            self.assertNotIn(secreto, informe)
            self.assertNotIn(secreto, repr(r))

    def test_las_etiquetas_conservan_el_orden_de_la_linea(self):
        linea = evento("DEBUG", f"dx={DX_FICTICIO} paciente_id={PACIENTE_FICTICIO} "
                                f"nombre={NOMBRE_FICTICIO}")
        r, _ = self._informe([linea])
        self.assertEqual(r.lineas_pacientes[0].etiquetas, ("dx", "paciente_id", "nombre"))

    def test_valor_con_varias_palabras_no_deja_ninguna_visible(self):
        linea = evento("DEBUG", f"nombre={NOMBRE_FICTICIO} SEGUNDO-MARCADOR-E5 dx=x")
        _, informe = self._informe([linea])
        self.assertNotIn(NOMBRE_FICTICIO, informe)
        self.assertNotIn("SEGUNDO-MARCADOR-E5", informe)

    def test_campo_en_formato_json_tambien_se_detecta(self):
        linea = evento("DEBUG", '{"nombre":"%s","dx":"%s"}' % (NOMBRE_FICTICIO, DX_FICTICIO))
        r, informe = self._informe([linea])
        self.assertEqual(r.total_lineas_pacientes, 1)
        self.assertNotIn(NOMBRE_FICTICIO, informe)
        self.assertNotIn(DX_FICTICIO, informe)

    def test_correo_etiquetado_se_muestra_solo_como_etiqueta(self):
        r, informe = self._informe([evento("DEBUG", f"correo={CORREO_FICTICIO}")])
        self.assertEqual(r.lineas_pacientes[0].etiquetas, ("correo",))
        self.assertNotIn(CORREO_FICTICIO, informe)

    def test_linea_solo_con_importe_no_es_linea_de_paciente(self):
        r, informe = self._informe([evento("INFO", "Procesando X valor 987654321")])
        self.assertEqual(r.total_lineas_pacientes, 0)
        self.assertEqual(r.importes_sin_enmascarar, 1)
        self.assertEqual(r.personales_sin_enmascarar, 0)
        self.assertIn("ninguna", informe)
        self.assertNotIn("987654321", informe)

    def test_valores_ya_redactados_se_muestran_con_la_marca_del_analizador(self):
        r, informe = self._informe([evento("DEBUG", "paciente_id=[REDACTADO] dx=[REDACTADO]")])
        self.assertEqual(r.personales_sin_enmascarar, 0)
        self.assertIn(f"paciente_id={an.MARCA_MASCARA}", informe)
        self.assertNotIn("[REDACTADO]", informe)

    def test_distingue_personales_sin_enmascarar_de_importes(self):
        r, informe = self._informe([
            evento("DEBUG", f"paciente_id={PACIENTE_FICTICIO} valor 987654321")])
        self.assertEqual(r.personales_sin_enmascarar, 1)
        self.assertEqual(r.importes_sin_enmascarar, 1)
        self.assertIn("datos personales o clínicos: 1; importes: 1", informe)

    def test_componente_con_forma_no_tecnica_no_se_muestra(self):
        linea = evento("DEBUG", f"dx={DX_FICTICIO}", comp=f"x {NOMBRE_FICTICIO}")
        _, informe = self._informe([linea])
        self.assertIn("[componente-no-mostrado]", informe)
        self.assertNotIn(NOMBRE_FICTICIO, informe)

    def test_nivel_no_reconocido_no_se_reproduce(self):
        linea = evento("ZZNIVELX", f"dx={DX_FICTICIO}")
        _, informe = self._informe([linea])
        self.assertIn("NIVEL-NO-RECONOCIDO", informe)
        self.assertNotIn("ZZNIVELX", informe)

    def test_limite_de_lineas_mostradas_conserva_el_total(self):
        lineas = [evento("DEBUG", f"dx={DX_FICTICIO}") for _ in range(an.MAX_LINEAS_PACIENTES + 5)]
        r, informe = self._informe(lineas)
        self.assertEqual(r.total_lineas_pacientes, an.MAX_LINEAS_PACIENTES + 5)
        self.assertEqual(len(r.lineas_pacientes), an.MAX_LINEAS_PACIENTES)
        self.assertIn("5 línea(s) más no mostradas", informe)

    def test_sin_lineas_de_pacientes_lo_indica(self):
        _, informe = self._informe([evento("INFO")])
        self.assertIn("Líneas con datos de pacientes", informe)
        self.assertIn("ninguna", informe)

    def test_informe_de_main_incluye_las_lineas_enmascaradas(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / an.ARCHIVO_A).write_text(
                evento("DEBUG", f"paciente_id={PACIENTE_FICTICIO} dx={DX_FICTICIO}"),
                encoding="utf-8")
            (d / an.ARCHIVO_B).write_text("\n".join(csv_texto(filas_bot([5, 5, 5, 5]))),
                                         encoding="utf-8")
            (d / an.ARCHIVO_C).write_text("\n".join(colas_texto([("q.t", 1, 1)])),
                                         encoding="utf-8")
            an.main(["--anexos", str(d), "--salida", str(d / "S.txt")])
            texto = (d / "S.txt").read_text(encoding="utf-8")
        self.assertIn(f"dx={an.MARCA_MASCARA}", texto)
        for secreto in SECRETOS:
            self.assertNotIn(secreto, texto)


if __name__ == "__main__":
    unittest.main()