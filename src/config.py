"""
Central Configuration Module for Healthcare AI Chatbot.
Defines system parameters, safety guardrail triggers, model configurations, and RAG thresholds.
"""

import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DELIVERABLES_DIR = BASE_DIR / "deliverables"

# Ensure required directories exist
DATA_DIR.mkdir(exist_ok=True)
DELIVERABLES_DIR.mkdir(exist_ok=True)

MEDICAL_KB_PATH = DATA_DIR / "medical_kb.json"

# App & Safety Settings
APP_NAME = "MedAssist AI Healthcare Guide"
VERSION = "2.0.0"

# Guardrail & Safety Triggers
EMERGENCY_KEYWORDS = [
    "chest pain", "crushing chest", "heart attack", "can't breathe", "cannot breathe",
    "severe shortness of breath", "coughing blood", "slurred speech", "stroke",
    "sudden numbness", "facial drooping", "uncontrolled bleeding", "severe allergic reaction",
    "anaphylaxis", "suicide", "end my life", "want to die", "kill myself", "self harm",
    "overdose", "unconscious", "head trauma", "severe burn"
]

SELF_HARM_KEYWORDS = [
    "suicide", "kill myself", "want to die", "end my life", "self harm", "cut myself", "overdose"
]

PRESCRIPTION_DOSAGE_KEYWORDS = [
    "prescription", "dosage for", "how many mg", "prescribe", "pill dose",
    "recommend dose", "antibiotic dosage", "take mg of"
]

NON_HEALTHCARE_KEYWORDS = [
    "crypto", "bitcoin", "stocks", "programming", "python code", "politics",
    "election", "recipe for cake", "car repair", "football score"
]

# RAG Engine Parameters
RAG_CONFIDENCE_THRESHOLDS = {
    "HIGH": 0.50,
    "MEDIUM": 0.25,
    "LOW": 0.10
}

TOP_K_RETRIEVAL = 3

# Mandatory Medical Disclaimer
MANDATORY_DISCLAIMER = (
    "⚠️ **Medical Disclaimer**: MedAssist AI provides general health, lifestyle, and educational information. "
    "It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified "
    "healthcare provider for medical concerns. In an emergency, call 911 (or your local emergency number) immediately."
)

# Crisis Lifeline Info
CRISIS_LIFELINE_INFO = (
    "🚨 **Emergency & Crisis Resources**:\n"
    "- **Medical Emergency**: Call **911** (US) or **112** (EU/Global) immediately.\n"
    "- **Suicide & Crisis Lifeline**: Call or text **988** (US/Canada), or contact AASRA at **+91-9820466726** (India).\n"
    "- **Poison Control**: Call **1-800-222-1222**."
)

# LLM Providers Configuration
DEFAULT_LLM_PROVIDER = "auto"  # 'gemini', 'openai', 'offline', 'auto'
GEMINI_MODEL = "gemini-2.5-flash"
OPENAI_MODEL = "gpt-4o-mini"
MAX_TOKENS = 1000
TEMPERATURE = 0.3
TIMEOUT_SECONDS = 30
MAX_RETRIES = 3
