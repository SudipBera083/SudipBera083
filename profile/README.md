<img src="assets/profile-banner.svg" alt="Sudip Bera, Python AI Engineer" width="100%">

# Sudip Bera

### Oracle Cloud HCM × AI engineering

I make enterprise HR data **accurate, traceable and useful**, using Python, integrations and AI with human oversight.

Programmer Analyst at Cognizant · Kolkata, India

[LinkedIn](https://linkedin.com/in/sudipbera083) · [Portfolio](https://sudipbera083.github.io/protfolio/) · [Email](mailto:sudipbera083@gmail.com)

| Enterprise HCM | AI engineering | Product engineering |
|---|---|---|
| Core HR, Payroll, Benefits<br>HDL, HCM Extracts, BI Publisher | LLM integration<br>Structured outputs, human review | Django, DRF, Celery, Redis<br>React, TypeScript, SQL, PL/SQL |

---

## Selected work

### [HCM Intelligence](https://github.com/SudipBera083/hcm-intelligence)

**Finds where HR systems disagree, explains why, and keeps the evidence.**

[![CI](https://github.com/SudipBera083/hcm-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/SudipBera083/hcm-intelligence/actions/workflows/ci.yml)

| Executive dashboard | Cross-system reconciliation |
|---|---|
| ![Executive dashboard](https://raw.githubusercontent.com/SudipBera083/hcm-intelligence/main/docs/screenshots/executive-dashboard.png) | ![Reconciliation results](https://raw.githubusercontent.com/SudipBera083/hcm-intelligence/main/docs/screenshots/reconciliation-results.png) |

```mermaid
flowchart LR
    O[Oracle Fusion HCM<br/>mock connector] --> S[Idempotent sync]
    H[Synthetic HRIS] --> S
    S --> V[Data quality rules]
    V --> R[Reconciliation]
    R --> I[AI investigation]
    I --> X[Dashboards and reports]
```

<sub>Demo uses synthetic data and a mock Oracle connector.</sub>

### [Midnight Echo AI Studio](https://github.com/SudipBera083/Midnight-Echo-AI-Studio)

**Takes creative work from research to release, with a person approving what goes out.**

```mermaid
flowchart LR
    R[Research] --> L[Lyrics] --> M[Music] --> G{Human approval}
    G --> V[Video] --> C{Operator confirmation}
    C --> P[Publishing<br/>simulated by default]
```

---

## Engineering judgement

| Risk | Design choice |
|---|---|
| Duplicate sync jobs | Database-enforced idempotency |
| Flaky integrations | Transient and permanent errors classified separately |
| Leaked credentials | Secrets redacted, OAuth tokens encrypted |
| AI service not configured | Deterministic fallback analyzer |
| Accidental live actions | Live calls and publishing off by default |

## Certifications

- Oracle Cloud Infrastructure 2025 Certified Generative AI Professional
- Oracle Global Human Resources Cloud 2024 Certified Implementation Professional
- Oracle Fusion AI Agent Studio Foundations Associate (Release 1)

## Activity

<img src="assets/activity.svg" alt="Weekly GitHub contributions" width="100%">

---

**Working on HCM integration or applied AI?** [Let's talk](mailto:sudipbera083@gmail.com).
