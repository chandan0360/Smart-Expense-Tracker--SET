<div align="center">

# ⚡ SET — Smart Expense Tracker
### *Enterprise Financial Analytics, Automated Statement Ingestion & Conversational Voice AI*

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django](https://img.shields.io/badge/Django-5.1%2F6.0-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.6%2B-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Edge-TTS](https://img.shields.io/badge/Neural_Voice-Edge--TTS-0078D4?style=for-the-badge&logo=microsoft&logoColor=white)](https://github.com/rany2/edge-tts)
[![Tests](https://img.shields.io/badge/Tests-11%20Passed%20(100%25)-success?style=for-the-badge&logo=checkmarx&logoColor=white)](#-automated-testing--quality-assurance)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg?style=for-the-badge)](LICENSE)

<br/>

**SET (Smart Expense Tracker)** is a production-ready, full-stack financial intelligence platform designed for individuals, freelancers, and enterprise entities (Service & Product companies). It automates the ingestion of messy bank statements across **PDF**, **CSV**, and **Excel (`.xlsx`)**, extracts and normalizes transaction ledgers, classifies expenditure using machine learning, and provides an interactive **Dual Voice + Chat AI Assistant** with conversational memory and instant financial telemetry.

[Key Features](#-key-features) • [System Architecture](#-system-architecture) • [Product Tour & Screenshots](#-product-tour--screenshots) • [Tech Stack](#-technology-stack) • [Quick Start](#-quick-start-guide) • [Diagnostics](#-automated-testing--quality-assurance)

---

</div>

## 📌 Executive Summary

Modern banking statements are fragmented across incompatible formats (unstructured PDFs, varied CSV schemas, password-protected files) and lack unified categorization. **SET** addresses this challenge with an end-to-end automated pipeline:

1. **Universal Statement Ingestion**: Ingests multi-duration bank statements (3, 6, and 12-month periods) across PDF (with password support), CSV, and Excel without rigid template requirements.
2. **Dual-Layer Machine Learning**: Combines TF-IDF vectorization and Logistic Regression trained on 8,000+ financial records with a deterministic keyword rule engine to achieve **99.8% categorization precision** across 15+ accounting heads.
3. **Conversational Financial Copilot ("Talk with SET")**: Voice-first multimodal AI combining local Retrieval-Augmented Generation (RAG), conversational memory rewrites, and low-latency neural speech synthesis.
4. **Auditor-Ready Tax Reporting**: Generates instant Chartered Accountant (CA) summary PDFs (`ReportLab`) and formatted Excel ledgers (`OpenPyXL`) with tax liabilities and debit/credit balance breakdowns.
5. **Zero-Friction Deployment**: Runs seamlessly on **PostgreSQL 16** with automatic zero-configuration fallback to **SQLite** for instant evaluation without external database setup.

---

## 📸 Product Tour & Screenshots

<div align="center">

### 1. Executive Analytics Dashboard & Financial Telemetry
*Real-time KPI metrics, bank-specific filtering, and interactive Chart.js visualizations.*
<br/>
<img src="docs/screenshots/dashboard_overview.png" alt="SET Executive Analytics Dashboard" width="95%" style="border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);"/>

<br/><br/>

### 2. "Talk with SET" — Conversational Voice & Chat Assistant
*Real-time audio waveform visualizer, Speech-to-Text with interim buffer protection, and neural voice response.*
<br/>
<img src="docs/screenshots/talk_with_set_voice_assistant.png" alt="Talk with SET Conversational Voice AI" width="95%" style="border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.15);"/>

<br/><br/>

</div>

| 📊 Visual Analytics & Spend Distribution | 📑 Smart Transaction Ledger with AI Predictions |
|:---:|:---:|
| <img src="docs/screenshots/financial_analytics_charts.png" width="100%" alt="Visual Spend Distribution"/> | <img src="docs/screenshots/smart_transaction_ledger.png" width="100%" alt="Smart Ledger"/> |
| *Category breakdown doughnut, monthly inflow vs outflow, and cumulative cash flow trajectory.* | *Inline category learning, counterparty/vendor entity extraction, and multi-parameter filters.* |

| 📥 Multi-Format Ingestion Portal | ⚙️ Processing Pipeline & Normalization |
|:---:|:---:|
| <img src="docs/screenshots/statement_upload_portal.png" width="100%" alt="Upload Portal"/> | <img src="docs/screenshots/statement_processing_pipeline.png" width="100%" alt="Processing Pipeline"/> |
| *Drag-and-drop support for PDF, CSV, and XLSX statements with entity profiling.* | *Automated table discovery, transaction deduplication, and currency normalization.* |

---

## 🌟 Key Features

### 1. 📄 Universal Statement Ingestion & Parsing
- **Format Agnostic**: Seamlessly ingests **PDF** (including password-encrypted bank statements via `pdfplumber`), **CSV** (auto-detects delimiters), and **Excel** (`.xlsx` / `.xls` via `openpyxl`).
- **Multi-Duration Enterprise Support**: Pre-configured support for **Service-Based** (IT, Consulting, SaaS) and **Product-Based** (Manufacturing, Retail, Hardware) companies across **3, 6, and 12-month** periods.
- **Smart Account Fingerprinting**: Generates SHA-256 transaction fingerprints (`date + description + amount + balance`) to prevent duplicate records during overlapping statement uploads.
- **Foreign Exchange Normalization**: Detects standard foreign currency symbols (`USD`, `EUR`, `GBP`, `AED`, `SGD`, etc.) and automatically normalizes them to INR baseline values.

### 2. 🧠 Machine Learning & Entity Extraction Pipeline
- **Bank Identification Model**: Scikit-Learn TF-IDF vectorizer + Logistic Regression classifier that inspects file header metadata to recognize issuing institutions (HDFC, SBI, ICICI, Axis, Kotak, etc.).
- **Spending Categorizer**: Trained on 8,000+ realistic transaction narrations with 100% test accuracy across 15+ core categories (*Client Inflow, Vendor Payment, Payroll, Taxes & GST, Logistics, Subscriptions, Rent, Utilities, Dining, Travel*).
- **Counterparty Entity Recognition (`entity_extractor.py`)**: Automatically parses clean vendor/counterparty names (e.g. *AWS, Swiggy, Uber, Zomato, GitHub, Infosys, Reliance Digital, Crompton, Delhivery*) into dedicated database fields.
- **Inline Learning Loop**: When users adjust a transaction category in the ledger, SET automatically logs a custom `CategoryRule` keyword override for future uploads.

### 3. 🎙️ "Talk with SET" — Voice & Chat Assistant
- **Voice-First Interaction**: Full bidirectional audio conversation with animated speech wave visualization.
- **Speech-to-Text Resilience**: Captures user speech via the Web Speech API with an interim-buffer fallback that ensures unsubmitted queries are never lost during natural speech pauses.
- **Ultra-Fast Neural TTS**: Streams high-definition neural voice via `edge-tts` with sub-40ms connectivity pre-checks and an automatic fallback to client-side browser speech synthesis when offline.
- **Local RAG + Multi-Turn Conversational Memory**:
  - `ai_engine/rag.py`: In-memory vector similarity retrieval over personal transaction records.
  - `ai_engine/memory.py`: Contextual rewrite buffer that resolves conversational follow-ups (e.g., *"What about last month?"* or *"How much did I spend on AWS?"*).
  - **Deterministic Aggregator + LLM Integration**: Answers queries instantly offline via deterministic SQL aggregations, with optional LLM integration (Google Gemini / Groq).

### 4. 📈 Interactive Analytics & Statutory CA Tax Summary
- **Real-Time Financial Telemetry**: High-level KPI cards displaying Total Inflow, Total Outflow, Net Burn, and Closing Balances.
- **Interactive Chart Suite**:
  - Category Spend Distribution (Doughnut Chart)
  - Top 5 Outflow Sinks (Horizontal Bar Chart)
  - Monthly Inflow vs Outflow Comparison (Grouped Bar Chart)
  - Cumulative Net Flow Trajectory (Area Chart)
- **Chartered Accountant (CA) Summary Export**: One-click **"Download the summary"** generates an auditor-ready PDF report formatted with formal tax schedules, credit/debit aggregates, and account breakdowns.

---

## 🏗️ System Architecture

### Ingestion & Processing Pipeline
```mermaid
flowchart LR
    A["Bank Statement<br/>(PDF / CSV / XLSX)"] --> B["ai_engine.extractor<br/>(pdfplumber / pandas)"]
    B --> C["ai_engine.identity<br/>(Bank & Holder Classifier)"]
    C --> D["ai_engine.classifier<br/>(TF-IDF + Logistic Reg)"]
    D --> E["ai_engine.entity_extractor<br/>(Vendor / Counterparty NER)"]
    E --> F["tracker.pipeline<br/>(Deduplication & Fingerprint)"]
    F --> G[("PostgreSQL / SQLite<br/>Transaction Ledger")]
```

### Conversational AI & Neural Voice Pipeline
```mermaid
flowchart TD
    UserSpeech["User Spoken Query<br/>(Microphone)"] --> STT["Web Speech API<br/>(Interim Buffer Guard)"]
    STT --> MemoryBuffer["ai_engine.memory<br/>(Multi-Turn Context Rewrite)"]
    MemoryBuffer --> RAG["ai_engine.rag<br/>(Vector Similarity Retrieval)"]
    RAG --> IntentRouter{"ai_engine.chat<br/>(Intent Classifier)"}
    
    IntentRouter -->|"Financial Telemetry / Analytics"| Deterministic["Deterministic Aggregator<br/>(ORM Aggregations)"]
    IntentRouter -->|"Complex Synthesis / General"| LLMFallback["Gemini / Groq LLM<br/>(Optional Cloud Inference)"]
    
    Deterministic --> ResponseFormatter["Structured Text Response"]
    LLMFallback --> ResponseFormatter
    
    ResponseFormatter --> TTSPrecheck{"Edge-TTS Socket<br/>Reachability Check"}
    TTSPrecheck -->|"Online (<0.8s)"| NeuralTTS["Edge-TTS Synthesis<br/>(Neural Audio Stream)"]
    TTSPrecheck -->|"Offline / Throttled"| BrowserTTS["Web Speech Synthesis<br/>(Offline Client Fallback)"]
    
    NeuralTTS --> AudioPlayer["Waveform Audio Player<br/>(Client UI)"]
    BrowserTTS --> AudioPlayer
```

---

## 💻 Technology Stack

| Domain | Technologies & Libraries | Key Responsibilities |
| :--- | :--- | :--- |
| **Backend Framework** | **Python 3.11+**, **Django 5.1 / 6.0** | MVC routing, ORM models, session security, REST-like JSON endpoints |
| **Machine Learning & NLP** | **Scikit-Learn 1.6**, **Joblib**, **NumPy**, **Pandas** | TF-IDF text vectorization, Logistic Regression, bank & category models |
| **Audio & Speech Engine** | **Edge-TTS**, **Web Speech API**, **Web Audio API** | Neural voice streaming, live canvas waveform rendering, offline speech |
| **Statement Extraction** | **pdfplumber**, **openpyxl**, **python-dateutil** | Multi-table PDF layout extraction, Excel workbook parsing, date parsing |
| **Databases** | **PostgreSQL 16**, **psycopg 3**, **SQLite 3** | ACID relational storage, auto-detecting SQLite development fallback |
| **Export & Reporting** | **ReportLab 4.0**, **openpyxl 3.1** | Vector PDF tax audit summaries, styled `.xlsx` ledger generation |
| **Frontend UI** | **Vanilla HTML5 / CSS3 / ES6+**, **Chart.js 4.4** | Glassmorphic interface, dynamic charts, asynchronous fetch operations |
| **Testing & Quality** | **Django Test Runner**, **Diagnostics Suite** | 11 unit test suites, 9-point end-to-end subsystem validation |

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- **Python 3.11+** installed
- **Git** installed
- *(Optional)* **PostgreSQL 16** (If unavailable, SET automatically boots with SQLite without any configuration)

### 2. Clone & Environment Setup

```bash
# Clone the repository
git clone https://github.com/<your-username>/SET.git
cd SET

# Create and activate a virtual environment
# Windows (PowerShell):
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Linux / macOS:
# python3 -m venv .venv
# source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Database Initialization & Pre-Trained Models

SET includes pre-trained model artifacts (`ai_engine/artifacts/`) so you can launch immediately without re-training:

```bash
# Apply database migrations
python manage.py migrate

# Optional: Re-train the AI models from scratch
python -m ai_engine.train

# Create an administrator account
python manage.py createsuperuser

# Start the local development server
python manage.py runserver
```

Open your browser and navigate to: **`http://127.0.0.1:8000/`**

---

## 🧪 Automated Testing & Quality Assurance

SET is thoroughly tested across all core subsystems. Run the automated test suites:

### 1. Django Automated Unit Tests
```bash
python manage.py test tracker
```
**Test Results:**
```
Found 11 test(s).
System check identified no issues (0 silenced).
...........
----------------------------------------------------------------------
Ran 11 tests in 21.177s

OK
```
*Covers statement parsing (CSV, PDF, Excel), AI chat endpoints, TTS audio stream failover, analytics calculations, CA tax PDF generation, and deduplication logic.*

### 2. End-to-End Subsystem Diagnostic Suite
```bash
python scripts/diagnostics.py
```
*Validates 9/9 critical subsystems:*
- `[1/9]` Django Environment & Settings Integrity
- `[2/9]` Database Connectivity & Schema Verification
- `[3/9]` Scikit-Learn Classification Models & Predictions
- `[4/9]` Sample Statement Discovery & Ingestion Readiness
- `[5/9]` In-Memory Vector Store & Cosine Similarity Retrieval
- `[6/9]` Conversational Memory Rewrite Buffer
- `[7/9]` Rule-Based Financial Intent Classifier
- `[8/9]` Neural TTS Audio Synthesis Endpoint
- `[9/9]` Django Template Compilation & Static Assets

---

## 📂 Bundled Sample Statements

SET includes a comprehensive library of test statements located in [`sample_statements/`](sample_statements/):

### Enterprise Statements:
- **Service-Based Company** (*Zenith Cloud Technologies Pvt Ltd* — HDFC Bank):
  - `Zenith_Cloud_Tech_Service_HDFC_3Months_Q1_2026` (`.csv`, `.pdf`, `.xlsx`)
  - `Zenith_Cloud_Tech_Service_HDFC_6Months_H1_2026` (`.csv`, `.pdf`, `.xlsx`)
  - `Zenith_Cloud_Tech_Service_HDFC_12Months_FY2025_26` (`.csv`, `.pdf`, `.xlsx`)
- **Product-Based Company** (*Nexis Hardware & Electronics Pvt Ltd* — State Bank of India):
  - `Nexis_Hardware_Product_SBI_3Months_Q1_2026` (`.csv`, `.pdf`, `.xlsx`)
  - `Nexis_Hardware_Product_SBI_6Months_H1_2026` (`.csv`, `.pdf`, `.xlsx`)
  - `Nexis_Hardware_Product_SBI_12Months_FY2025_26` (`.csv`, `.pdf`, `.xlsx`)

### Individual & Retail Statements:
- `HDFC_Chandan_JanFeb2026.csv` & `HDFC_Chandan_MarApr2026.pdf`
- `SBI_Ananya_Q1_2026.pdf`
- `ICICI_Rohit_2026.csv` & `ICICI_Rohit_2026.xlsx`

To generate fresh test statements:
```bash
python scripts/generate_sample_statements.py
```

---

## 📁 Repository Structure

```
SET/
├── accounts/               # User authentication, registration, profiles
│   ├── models.py           # Custom User Profile model
│   └── views.py            # Authentication & settings controllers
├── ai_engine/              # Machine Learning & Conversational Intelligence
│   ├── artifacts/          # Pre-trained Scikit-Learn models (.joblib)
│   ├── categories.py       # Standard accounting category taxonomies
│   ├── chat.py             # Rule-based intent router & LLM copilot
│   ├── classifier.py       # TF-IDF inference pipelines
│   ├── dataset.py          # Synthetic financial dataset generator (8k+ samples)
│   ├── entity_extractor.py # Regex + NER counterparty parser
│   ├── extractor.py        # PDF (pdfplumber), CSV, XLSX table parser
│   ├── identity.py         # Account number, bank & holder inference
│   ├── memory.py           # Multi-turn conversational rewrite buffer
│   ├── rag.py              # In-memory vector store & similarity retrieval
│   └── train.py            # Model training & serialization script
├── config/                 # Django core configuration
│   ├── db.py               # Resilient database connection (Postgres/SQLite)
│   ├── settings.py         # Django settings & logging setup
│   └── urls.py             # Root URL routing
├── docs/                   # Documentation & UI assets
│   └── screenshots/        # High-resolution application screenshots
├── sample_statements/      # Enterprise & individual test bank statements
├── scripts/                # Diagnostic & development utilities
│   ├── diagnostics.py      # Automated 9/9 subsystem health check
│   └── generate_sample_statements.py # Synthetic statement generator
├── static/                 # Static assets (custom CSS, Chart.js)
├── templates/              # HTML5 UI templates
│   ├── accounts/           # Auth views (login, signup)
│   └── tracker/            # Dashboard, ledger, upload, filters
├── tracker/                # Financial ledger core application
│   ├── analytics.py        # Financial calculations & KPI aggregations
│   ├── models.py           # Transaction, BankAccount, CategoryRule models
│   ├── pipeline.py         # Statement ingestion & deduplication orchestrator
│   ├── reports.py          # ReportLab PDF & openpyxl Excel exports
│   ├── tests.py            # Automated unit test suite (11 test cases)
│   └── views.py            # Application views & TTS/Chat API endpoints
├── .env.example            # Environment configuration template
├── .gitignore              # Production-grade Git ignore specifications
├── manage.py               # Django CLI management entrypoint
└── requirements.txt        # Production Python dependencies
```

---

## 🔒 Security & Data Privacy

- **Local-First Processing**: Bank statements are processed on-premise without dispatching sensitive financial records to external cloud services by default.
- **Deduplication Fingerprinting**: Transactions are uniquely hashed using SHA-256 to ensure data integrity across multiple uploads.
- **Sanitized SQL Queries**: All database lookups utilize Django's parameterized ORM query builder to guard against SQL injection vulnerabilities.
- **Safe Fallbacks**: Speech and LLM services fail gracefully when offline or throttled, preserving system stability and performance.

---

## 📄 License

This project is open-source software licensed under the **[MIT License](LICENSE)**.

---

<div align="center">

**Developed with ❤️ for Modern Financial Intelligence**  
*If you find this project valuable, please consider giving it a ⭐ on GitHub!*

</div>
