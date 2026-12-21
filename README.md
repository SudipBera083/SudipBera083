<div align="center">

<img src="assets/profile-banner.svg" alt="Sudip Bera: Python AI Engineer, Backend Systems and Intelligent Automation" width="100%">

<br/>

# Oracle Cloud HCM Specialist × Python AI Engineer

**I connect enterprise HR systems with AI, backend engineering and automation.**

Programmer Analyst at Cognizant · Kolkata, India

<a href="https://linkedin.com/in/sudipbera083"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn"></a>
<a href="https://sudipbera083.github.io/protfolio/"><img src="https://img.shields.io/badge/Portfolio-Explore-0F766E?style=for-the-badge&logo=firefox&logoColor=white" alt="Portfolio"></a>
<a href="mailto:sudipbera083@gmail.com"><img src="https://img.shields.io/badge/Email-Get_in_touch-111827?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>

</div>

---

## Start here

| You are | In short | Jump to |
|---|---|---|
| **Recruiter** | Oracle Cloud HCM and Python AI engineer, Oracle certified | [Skills](#core-expertise) · [Certifications](#certifications) |
| **Business stakeholder** | I help HR data stay accurate, traceable and reportable | [What I solve](#what-i-solve) |
| **Senior developer** | Django, Celery and React systems with safety designed in | [Engineering decisions](#engineering-decisions) |

---

## What I solve

| Challenge | What I bring |
|---|---|
| HCM data has to move reliably | HDL integrations, HCM Extracts, REST APIs, idempotent sync |
| Business needs answers from HR data | BI Publisher reports, SQL and PL/SQL |
| Production issues need root-cause analysis | Technical support across Core HR, Payroll and Benefits |
| AI has to work inside real processes | Structured LLM outputs, orchestration, human review |
| Ideas need to become products | Django, DRF, Celery, Redis, React and TypeScript |

<details>
<summary><b>Expertise map</b></summary>

```mermaid
mindmap
  root((Sudip Bera))
    Oracle Cloud HCM
      Core HR
      Payroll and Benefits
      HDL and HCM Extracts
      BI Publisher
    AI Engineering
      LLM integration
      Structured outputs
      Human review
    Backend
      Django and DRF
      Celery and Redis
      SQL and PL/SQL
    Frontend
      React
      TypeScript
```

</details>

## How I take a problem to production

```mermaid
flowchart LR
    A[Business process] --> B[Data model and API design]
    B --> C[Build and integrate]
    C --> D[Test and validate]
    D --> E[Document and release]
    E --> F[Monitor and troubleshoot]
    F -. feedback .-> A
```

## Flagship projects

### 🧬 [HCM Intelligence](https://github.com/SudipBera083/hcm-intelligence)
**Where my Oracle HCM and AI engineering meet.**

- Oracle Fusion HCM REST connector with a mock mode
- Data quality validation and cross-system reconciliation
- Gemini-powered investigations with a deterministic fallback
- Idempotent synchronisation and Celery background processing
- React and TypeScript frontend with backend and frontend tests

[![CI](https://github.com/SudipBera083/hcm-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/SudipBera083/hcm-intelligence/actions/workflows/ci.yml)

**The business problem:** employee records drift between HR, payroll and benefits systems, so a terminated employee can still show as active. HCM Intelligence detects the mismatch, investigates the cause and produces audit-ready evidence.

| Executive dashboard | Cross-system reconciliation |
|---|---|
| ![Executive dashboard](https://raw.githubusercontent.com/SudipBera083/hcm-intelligence/main/docs/screenshots/executive-dashboard.png) | ![Reconciliation results](https://raw.githubusercontent.com/SudipBera083/hcm-intelligence/main/docs/screenshots/reconciliation-results.png) |

<sub>Screens show synthetic demo data.</sub>

```mermaid
flowchart LR
    O[Oracle Fusion HCM<br/>mock connector] --> S[Idempotent sync]
    H[Synthetic HRIS] --> S
    S --> V[Data quality rules<br/>VAL-001 to VAL-018]
    V --> R[Identity resolution and<br/>reconciliation]
    R --> I[Evidence-backed<br/>AI investigation]
    I --> X[Dashboards, CSV and PDF reports]
```

**Data quality score weighting**

```mermaid
pie showData
    "Validity" : 30
    "Completeness" : 25
    "Consistency" : 25
    "Uniqueness" : 20
```

`Python` `Django` `DRF` `Celery` `Redis` `React` `TypeScript`

### 🎼 [Midnight Echo AI Studio](https://github.com/SudipBera083/Midnight-Echo-AI-Studio)
**A modular platform that orchestrates AI-assisted creative production.**

- Research, creative direction and lyric development workflows
- Pluggable music and video provider integrations with health monitoring
- YouTube analytics integration
- Human approval required for external publishing actions

```mermaid
flowchart LR
    R[Trend research] --> L[Lyrics and<br/>rubric scoring]
    L --> M[Music generation<br/>and audio checks]
    M --> G{Human approval}
    G --> V[Video assembly]
    V --> C{Operator confirmation}
    C --> P[Publishing<br/>simulated by default]
```

**Publishing safety sequence**

```mermaid
sequenceDiagram
    actor Op as Operator
    participant API as Django API
    participant Q as Celery worker
    participant Y as Upload provider
    Op->>API: Prepare release
    API-->>Op: PENDING_CONFIRMATION
    Op->>API: Confirm explicitly
    API->>Q: QUEUED job with idempotency key
    Q->>Y: Chunked resumable upload
    Y-->>Q: Offset and status
    Q-->>API: Progress events
```

`Python` `Django` `DRF` `Celery` `Redis` `React` `TypeScript`

### 🔬 Pathology Management System
A Django application covering patient and doctor records, lab tests, results, invoices and reports.

## Engineering decisions

| Risk | Design choice |
|---|---|
| Duplicate sync jobs | Database-enforced idempotency, returning `409 Conflict` |
| Flaky integrations | Transient and permanent errors are classified separately |
| Leaked credentials | Secrets redacted from errors, OAuth tokens encrypted |
| AI service not configured | Deterministic evidence analyzer as fallback |
| Accidental live actions | Live Oracle calls and YouTube publishing are off by default |
| Tenant data exposure | Organisation-scoped access with JWT authentication |

## Core expertise

**Oracle Cloud** · Fusion HCM (Core HR, Payroll, Benefits) · HDL · HCM Extracts · BI Publisher · Oracle Integration Cloud · ERP

**AI engineering** · LLM and API integration · Gemini · Prompt engineering · Structured outputs · Workflow orchestration

**Backend and data** · Python · Django · DRF · Celery · Redis · SQL · PL/SQL · PostgreSQL · MySQL

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,django,js,ts,react,html,css,postgres,mysql,redis,docker,git,github,githubactions&perline=7" alt="Technology stack">
</p>

## Certifications

- **Oracle Cloud Infrastructure 2025 Certified Generative AI Professional**
- **Oracle Global Human Resources Cloud 2024 Certified Implementation Professional**
- **Oracle Fusion AI Agent Studio Foundations Associate (Release 1)**

## How I engineer

- **Understand the business process first**, then design the APIs and data model.
- **Build for failure**, with safe re-runs and asynchronous processing.
- **Keep people in control** of consequential AI actions.
- **Test and document**, so others can run and trust the system.

## GitHub activity

<img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=SudipBera083&theme=github_dark" width="100%" alt="GitHub profile activity">

<img src="https://github-readme-activity-graph.vercel.app/graph?username=SudipBera083&theme=github-compact&hide_border=true&area=true" width="100%" alt="Contribution graph">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SudipBera083/SudipBera083/output/snake-dark.svg">
  <img src="https://raw.githubusercontent.com/SudipBera083/SudipBera083/output/snake.svg" width="100%" alt="Snake animation over the contribution calendar">
</picture>

---

<div align="center">

### Working on Oracle HCM integration or applied AI? Let's talk.

[Email](mailto:sudipbera083@gmail.com) · [LinkedIn](https://linkedin.com/in/sudipbera083) · [Portfolio](https://sudipbera083.github.io/protfolio/)

</div>
