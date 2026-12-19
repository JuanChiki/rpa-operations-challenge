# RPA Operations Challenge

**Technical Assessment — RPA Operations Analyst**

An operational analysis and automation support project developed as part of the technical recruitment process for **DSI Factory**.

---

## About the Project

This project addresses a simulated RPA production environment where multiple automation processes present operational incidents, performance degradation, processing backlogs and execution failures.

The objective is to demonstrate the ability to investigate technical incidents, identify potential root causes, prioritize operational risks, communicate with stakeholders and develop Python-based tools to support operational monitoring.

The project combines operational analysis, problem-solving, process automation and responsible AI-assisted development.

## Objectives

- Analyze production logs and identify relevant operational events.
- Investigate incidents and distinguish root causes from their consequences.
- Classify incidents according to their operational impact and urgency.
- Evaluate automation performance and execution reliability.
- Identify processing backlogs and queue-related issues.
- Develop a Python tool for automated operational reporting.
- Implement automated tests to validate functionality and data privacy.
- Propose an additional improvement to strengthen operational monitoring.
- Document the use of AI agents throughout the development process.

## Technologies

| Technology | Purpose |
|---|---|
| Python 3 | Operational analysis and automation |
| Git | Version control |
| GitHub | Repository and project delivery |
| Markdown | Technical documentation |
| Python Standard Library | Data processing and testing |
| Codex | AI-assisted development |

No external Python dependencies are intended for this project.

## Project Structure

```text
rpa-operations-challenge/
│
├── README.md
├── AGENTS.md
├── .gitignore
│
├── DIAGNOSTICO.md
├── TRIAGE.md
├── CLIENTE.md
├── MEJORA.md
├── BITACORA.md
│
├── analizador.py
├── SALIDA.txt
│
├── tests/
│   └── test_analizador.py
│
└── ia/
    └── sesiones/
        └── [AI interaction records]
```

*The structure represents the planned deliverables. Files and functionalities will be completed and validated throughout the project.*

## Project Components

### 1. Incident Diagnosis

Investigation of operational events using the provided technical information.

Includes:

- Incident timeline.
- Root cause investigation.
- Technical hypotheses.
- Evidence-based conclusions.

### 2. Incident Triage

Classification and prioritization of operational incidents based on their impact, urgency and service requirements.

Includes escalation criteria, initial response actions and operational decision-making.

### 3. Client Communication

Preparation of technical escalations and customer-facing communications.

The objective is to provide clear, transparent and professional updates without making unsupported commitments.

### 4. Python Operations Analyzer

Development of a Python-based tool to process operational information and generate reports.

Planned capabilities:

- Log level classification.
- Sensitive information masking.
- Execution performance analysis.
- Detection of unsuccessful executions.
- Queue backlog identification.
- Detection of abnormal dead-letter queue accumulation.

### 5. Automated Testing

Implementation of automated tests to validate the analyzer's behavior, including privacy-related requirements and expected outputs.

### 6. Additional Operational Improvement

Implementation of an additional initiative designed to improve monitoring, incident prevention or operational visibility.

### 7. AI Development Documentation

Documentation of AI-assisted development activities, including prompts, delegated tasks, verification procedures and human decisions.

## Development Approach

The project follows an incremental development workflow:

1. Environment preparation and repository configuration.
2. Operational investigation and incident diagnosis.
3. Incident prioritization and response planning.
4. Stakeholder and customer communication.
5. Python implementation.
6. Automated testing and validation.
7. Additional operational improvement.
8. Final documentation and delivery.

AI agents are used as development assistants under human supervision. All technical conclusions, implementation decisions and final validations remain the responsibility of the candidate.

## Privacy and Security

Data protection is a fundamental requirement of this project.

- Original assessment materials are kept outside the public repository.
- Sensitive information must be masked before processing or sharing.
- No patient-identifiable information should appear in reports, logs, tests or AI interaction records.
- Private files and local environment configurations are excluded through `.gitignore`.
- Testing uses independent fictional data whenever possible.

## Execution

The Python analyzer will be executed using:

```bash
python3 analizador.py
```

Automated tests will be executed using:

```bash
python3 -m unittest discover -s tests -v
```

These commands assume the corresponding implementation and test files have been completed.

## Project Status

**Development in progress.**

This repository is being developed incrementally as part of the RPA Operations Analyst technical assessment.

## Author

**Technical Assessment Candidate**

RPA Operations Analyst — DSI Factory

---

*This project is intended for technical evaluation and educational purposes. It does not interact with real production systems.*