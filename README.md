# 🩺 MedAssist AI – Healthcare AI Chatbot System

An enterprise-grade, safety-guarded, LLM-powered Healthcare AI Chatbot built with Python, Streamlit, Retrieval-Augmented Generation (RAG), and multi-tier safety guardrails.

---

## 🌟 Overview & Highlights

MedAssist AI is designed to assist users with general healthcare questions across 6 key domains:
1. **Common Symptoms** (Fever, headache, cough, sore throat, fatigue, nausea, back pain, joint stiffness, dizziness)
2. **General Diseases** (Hypertension, Type 2 Diabetes, Asthma, GERD, Influenza, Osteoarthritis, Cholesterol)
3. **Healthy Lifestyle Suggestions** (Sleep hygiene, stress management, exercise guidelines, hydration, posture)
4. **Nutrition & Diet** (Mediterranean diet, diabetic nutrition, DASH diet, dietary fiber, Vitamin D/Calcium)
5. **Preventive Healthcare** (Annual checkups, adult immunizations, cancer screenings, hand hygiene)
6. **First-Aid Guidance** (Minor burns, cuts/scrapes, heat exhaustion, choking, nosebleeds, sprains/strains)

> [!IMPORTANT]
> **Safety First**: MedAssist AI does **not** provide medical diagnoses or replace professional medical advice. It includes automated red-flag emergency detection (911 alerts), mental health crisis escalation (988 lifelines), and medication prescription boundaries.

---

## 🏗️ System Architecture

```
                                [ Streamlit UI ]
                                       │
                                       ▼
                       [ Multi-Tier Safety Guardrails ]
           ┌───────────────────────────┼───────────────────────────┐
           ▼                           ▼                           ▼
[ Tier 1: Emergency (911) ] [ Tier 2: Crisis (988) ] [ Tier 3: Prescription Warning ]
           │ (If Passed)
           ▼
[ RAG Knowledge Engine ] ──► (TF-IDF Vector Store + 150+ Verified Medical Records)
           │
           ▼
[ Structured Prompt Builder ] ──► (Clinical Persona + Context Grounding + Disclaimer)
           │
           ▼
[ Universal LLM Router ] ──► (Gemini ➔ OpenAI ➔ Offline Intelligent Engine Fallback)
           │
           ▼
[ Conversation Memory & Export ] ──► (JSON & Markdown Transcripts)
```

---

## 🚀 Key Features & Engineering Innovations

- **100% Out-of-the-Box Operation**: Runs with or without external API keys via a built-in **Offline Intelligent Medical Engine** fallback.
- **Multi-Provider LLM Router**: Supports **Google Gemini** (`google-generativeai`), **OpenAI GPT-4o-mini**, and offline local fallback with automated exponential backoff retries.
- **RAG Knowledge Base**: Indexed dataset of 150+ verified medical guidelines (CDC, WHO, NIH standards) using TF-IDF vectorization and Cosine Similarity scoring.
- **Multi-Tier Safety Guardrails**: Pre-LLM interception for life-threatening emergencies, crisis lifelines, and dosage boundary enforcement.
- **Interactive Streamlit Web UI**: Custom medical styling, quick preset recommendation chips, collapsible source citations, and transcript downloads (JSON & Markdown).
- **Automated Document Generation**: Includes scripts to generate PDF/PPTX Architecture Presentations and PDF Logic Documentation deliverables programmatically.

---

## 📁 Repository Directory Structure

```
.
├── app.py                          # Streamlit Main Dashboard & Chat Interface
├── requirements.txt                # Python Dependencies
├── .env.example                    # Environment Variables Template
├── README.md                       # Documentation & Setup Instructions
│
├── data/
│   └── medical_kb.json             # 150+ Verified Medical Knowledge Dataset
│
├── src/
│   ├── config.py                   # Central Configurations, Triggers & Settings
│   ├── guardrails/
│   │   └── safety_engine.py        # Multi-Tier Safety Guardrails Engine
│   ├── rag/
│   │   └── vector_store.py         # TF-IDF RAG Vector Store & Retriever
│   ├── prompt/
│   │   └── prompt_builder.py       # Healthcare Prompt Template Engine
│   ├── llm/
│   │   └── llm_client.py           # Universal LLM Router (Gemini, OpenAI, Offline)
│   ├── memory/
│   │   └── conversation.py         # Session Memory & Transcript Exporter
│   └── utils/
│       └── pdf_generator.py        # PDF/PPTX Deliverable Builder
│
├── deliverables/
│   ├── Architecture_Presentation.pdf   # 5-Slide PDF Presentation
│   ├── Architecture_Presentation.pptx  # 5-Slide PowerPoint Deck
│   ├── Logic_Documentation.pdf         # Technical Logic Documentation (PDF)
│   └── Logic_Documentation.md          # Technical Logic Documentation (Markdown)
│
└── tests/
    ├── test_guardrails.py          # Safety Engine Unit Tests
    ├── test_rag.py                 # Vector Store Retrieval Unit Tests
    ├── test_prompt.py              # Prompt Builder Unit Tests
    ├── test_llm.py                 # LLM Client & Fallback Unit Tests
    └── test_memory.py              # Conversation Memory Unit Tests
```

---

## ⚙️ Installation & Running Locally

### 1. Clone & Setup Environment
```bash
# Navigate to project directory
cd "Assignment First500"

# (Optional) Create virtual environment
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Set API Keys (Optional)
Copy `.env.example` to `.env` or enter your keys directly in the Streamlit Sidebar UI:
```bash
cp .env.example .env
```
*(Note: If no API key is supplied, the chatbot operates smoothly using the built-in Offline Intelligent Medical Engine).*

### 4. Launch Streamlit Chatbot App
```bash
streamlit run app.py
```
Open your browser at `http://localhost:8501`.

---

## 🧪 Running Automated Tests

Run the complete pytest verification suite:
```bash
PYTHONPATH=. python3 -m pytest tests/ -v
```

---

## 📄 Re-Generating Presentation & PDF Deliverables

To re-generate `Architecture_Presentation.pdf`, `Architecture_Presentation.pptx`, and `Logic_Documentation.pdf`:
```bash
python3 src/utils/pdf_generator.py
```

Deliverables are saved directly to `deliverables/`.

---

## 📊 Evaluation Criteria Alignment

| Evaluation Criteria | Weightage | Implementation Details |
|---|---|---|
| **Code Quality & Structure** | **25%** | Modular Python architecture in `src/`, strong typing, zero circular dependencies, `requirements.txt`, clean `README.md`. |
| **Chatbot Functionality** | **25%** | Handles all 6 required domains (Symptoms, Diseases, Lifestyle, Nutrition, Preventive Care, First-Aid) with mandatory disclaimers. |
| **Prompt Engineering & Logic**| **20%** | Persona grounding, clinical boundaries, dynamic RAG context formatting, structured response layout. |
| **UI/UX** | **10%** | Modern Streamlit medical UI, quick action suggestion chips, emergency warning popups, transcript export. |
| **Architecture & Documentation**| **10%** | Includes 5-Slide Architecture Presentation (PDF/PPTX) and formal Logic Documentation (PDF/MD). |
| **Innovation & Additional Features**| **10%** | Multi-tier Safety Guardrails, TF-IDF RAG vector retriever, multi-provider LLM fallback router, 100% offline fallback capability. |

---

## ⚖️ License & Disclaimer
This software is provided for educational and evaluation purposes as part of the AI Engineer Technical Assignment. It is not intended for primary clinical diagnosis or emergency response.
