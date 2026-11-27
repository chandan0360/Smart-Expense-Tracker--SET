# ⚡ SET — Smart Expense Tracker

**An AI-powered financial analytics and bank statement processing platform built with Django, Scikit-Learn, PostgreSQL, and Voice AI.**

`Python 3.11+` · `Django` · `Scikit-Learn` · `PostgreSQL / SQLite` · `Edge-TTS` · `Chart.js`

---

## ✨ Overview

**SET (Smart Expense Tracker)** automates personal and business expense tracking from raw bank statements. Upload **PDF**, **CSV**, or **Excel** statements, and SET extracts transactions, detects the bank and account holder, categorizes spending with Machine Learning, and lets you explore your finances through interactive charts or a **Voice + Chat AI Assistant**.

---

## 📸 Screenshots

### Dashboard & Analytics
![Dashboard Overview](docs/screenshots/dashboard_overview.png)

### Talk with SET (Voice & Chat Assistant)
![Talk with SET Voice Assistant](docs/screenshots/talk_with_set_voice_assistant.png)

| Visual Spend Charts | Smart Transaction Ledger |
| :---: | :---: |
| ![Financial Charts](docs/screenshots/financial_analytics_charts.png) | ![Transaction Ledger](docs/screenshots/smart_transaction_ledger.png) |

| Statement Upload Portal | Live Processing Pipeline |
| :---: | :---: |
| ![Upload Portal](docs/screenshots/statement_upload_portal.png) | ![Processing Pipeline](docs/screenshots/statement_processing_pipeline.png) |

---

## 🚀 Key Features

- **Multi-Format Statement Ingestion**: Parses **PDF** (including password-protected PDFs), **CSV**, and **Excel (`.xlsx` / `.xls`)** statements automatically.
- **ML Bank & Category Classification**: Uses **Scikit-Learn** (TF-IDF + Logistic Regression) to identify issuing banks (HDFC, SBI, ICICI, Axis, Kotak, etc.) and classify transactions across 15+ categories.
- **Vendor / Counterparty Extraction**: Automatically identifies merchants and vendors (e.g., *Swiggy, Zomato, Uber, AWS, GitHub, Infosys*).
- **Duplicate Protection**: Generates SHA-256 transaction fingerprints so overlapping uploads never create duplicate entries.
- **Talk with SET (Voice + Chat AI)**: Ask questions by voice or text (e.g., *"How much did I spend last month?"*), powered by local RAG retrieval, conversation memory, and neural voice synthesis (`edge-tts` with offline browser fallback).
- **Analytics & CA Tax Export**: Interactive Chart.js dashboards with one-click **PDF Tax Audit Summary** (`ReportLab`) and **Excel/CSV** exports.
- **Zero-Config Database Fallback**: Uses **PostgreSQL** in production and automatically falls back to **SQLite** if PostgreSQL is not running.

---

## 🛠️ Tech Stack

| Layer | Technologies |
| :--- | :--- |
| **Backend** | Python, Django |
| **Machine Learning** | Scikit-Learn (TF-IDF + Logistic Regression), Joblib, Pandas |
| **Statement Parsing** | `pdfplumber`, `openpyxl`, `python-dateutil` |
| **Voice & AI** | `edge-tts`, Web Speech API, Local RAG & Memory Buffer |
| **Database** | PostgreSQL (with automatic SQLite fallback) |
| **Frontend** | HTML5, CSS3, JavaScript, Chart.js |
| **Exports** | ReportLab (PDF), OpenPyXL (Excel) |

---

## ⚙️ Quick Start

```bash
# 1. Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1        # Windows PowerShell
# source .venv/bin/activate         # Linux / macOS

# 2. Install dependencies
pip install -r requirements.txt

# 3. Apply database migrations
python manage.py migrate

# 4. Create an admin/login account
python manage.py createsuperuser

# 5. Run the server
python manage.py runserver
```

Open **`http://127.0.0.1:8000/`** in your browser.  
*(Pre-trained ML models are already included in `ai_engine/artifacts/`, and sample bank statements are available in `sample_statements/`.)*

---

## 🧪 Tests & Diagnostics

```bash
# Run automated Django unit tests (11 tests)
python manage.py test tracker

# Run 9-point subsystem diagnostics
python scripts/diagnostics.py
```

---

## 📁 Project Structure

```text
SET/
├── accounts/           # Authentication & user profile management
├── ai_engine/          # ML models, extractor, entity recognition, RAG, chat
├── config/             # Django settings, URLs, DB config (PostgreSQL/SQLite)
├── docs/screenshots/   # Application UI screenshots
├── sample_statements/  # Sample CSV, PDF, and XLSX bank statements
├── scripts/            # Diagnostics & sample statement generator
├── static/             # CSS and Chart.js assets
├── templates/          # HTML templates
├── tracker/            # Core ledger, analytics, pipeline, reports, tests
├── manage.py
└── requirements.txt
```
