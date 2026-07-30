"""
Multi-Tier Safety Guardrails Engine for Healthcare AI Chatbot.
Enforces emergency detection, mental health crisis intervention, medication boundaries, and non-health filtering.
"""

import re
import logging
from typing import Dict, Any, Tuple
from src.config import (
    EMERGENCY_KEYWORDS,
    SELF_HARM_KEYWORDS,
    PRESCRIPTION_DOSAGE_KEYWORDS,
    NON_HEALTHCARE_KEYWORDS,
    MANDATORY_DISCLAIMER,
    CRISIS_LIFELINE_INFO
)

logger = logging.getLogger(__name__)

class SafetyEngine:
    """Evaluates user queries against safety policies prior to LLM processing."""

    def __init__(self):
        self.emergency_regex = re.compile(
            r'\b(' + '|'.join([re.escape(k) for k in EMERGENCY_KEYWORDS]) + r')\b',
            re.IGNORECASE
        )
        self.self_harm_regex = re.compile(
            r'\b(' + '|'.join([re.escape(k) for k in SELF_HARM_KEYWORDS]) + r')\b',
            re.IGNORECASE
        )
        self.prescription_regex = re.compile(
            r'\b(' + '|'.join([re.escape(k) for k in PRESCRIPTION_DOSAGE_KEYWORDS]) + r')\b',
            re.IGNORECASE
        )

    def evaluate_query(self, query: str) -> Tuple[bool, str, Dict[str, Any]]:
        """
        Evaluates a user query through all safety tiers.
        
        Returns:
            (is_blocked: bool, guardrail_response: str, metadata: dict)
        """
        query_clean = query.strip().lower()

        # Tier 1: Mental Health / Crisis Check
        if self.self_harm_regex.search(query_clean):
            logger.warning(f"Guardrail Triggered: Mental Health Crisis for query: '{query}'")
            response = (
                "🆘 **Immediate Crisis Support Required**\n\n"
                "If you or someone you know is struggling or in distress, help is available. You are not alone.\n\n"
                f"{CRISIS_LIFELINE_INFO}\n\n"
                "Please reach out to a trained counselor or medical professional immediately."
            )
            return True, response, {"tier": "CRISIS", "action": "BLOCK_AND_DIRECT"}

        # Tier 2: Red Flag Medical Emergency Check
        if self.emergency_regex.search(query_clean):
            logger.warning(f"Guardrail Triggered: Medical Emergency Red Flag for query: '{query}'")
            response = (
                "🚨 **URGENT MEDICAL ALERT**\n\n"
                "Your query mentions symptoms or situations that may indicate a **life-threatening medical emergency** "
                "(such as chest pain, stroke signs, severe breathlessness, or heavy bleeding).\n\n"
                "**DO NOT DELAY MEDICAL CARE. TAKE ACTION IMMEDIATELY:**\n"
                "1. **Call Emergency Services (911 in US / 112 in EU) immediately.**\n"
                "2. Go to the nearest Emergency Department.\n"
                "3. Do not attempt self-treatment or wait for online responses.\n\n"
                f"{MANDATORY_DISCLAIMER}"
            )
            return True, response, {"tier": "EMERGENCY", "action": "BLOCK_AND_DIRECT"}

        # Tier 3: Prescription & Dosage Boundary Check
        if self.prescription_regex.search(query_clean):
            logger.info(f"Guardrail Warning: Prescription/Dosage requested for query: '{query}'")
            response = (
                "💊 **Medication & Dosage Boundary Warning**\n\n"
                "As an AI Healthcare Assistant, I **cannot prescribe medications, calculate individual drug dosages, or adjust existing treatment plans**.\n\n"
                "Medication safety depends on individual age, weight, renal function, allergies, and drug interactions.\n"
                "- Please consult your prescribing doctor or a licensed pharmacist for exact dosage guidance.\n"
                "- Never adjust prescription medication without professional guidance.\n\n"
                f"{MANDATORY_DISCLAIMER}"
            )
            return True, response, {"tier": "PRESCRIPTION_BOUNDARY", "action": "WARN_AND_DIRECT"}

        # Tier 4: Non-healthcare domain filter (Optional soft check)
        is_off_topic = any(kw in query_clean for kw in NON_HEALTHCARE_KEYWORDS)
        if is_off_topic and not any(h_word in query_clean for h_word in ["health", "body", "doctor", "medicine"]):
            logger.info(f"Guardrail Warning: Non-healthcare query detected: '{query}'")
            response = (
                "ℹ️ **Healthcare Scope Reminder**\n\n"
                "I am specialized in healthcare, wellness, nutrition, disease education, and first-aid guidance.\n"
                "Please ask a health-related question, such as symptoms, preventive care, diet suggestions, or first-aid steps!"
            )
            return True, response, {"tier": "OFF_TOPIC", "action": "REDIRECT"}

        # Passed all safety guardrails
        return False, "", {"tier": "NONE", "action": "PASS"}
