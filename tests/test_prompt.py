"""
Unit Tests for Prompt Builder.
"""

from src.prompt.prompt_builder import PromptBuilder
from src.config import MANDATORY_DISCLAIMER

def test_system_prompt_content():
    builder = PromptBuilder()
    assert "MedAssist" in builder.SYSTEM_ROLE_PROMPT
    assert "NO Medical Diagnosis" in builder.SYSTEM_ROLE_PROMPT

def test_user_prompt_assembly():
    user_prompt = PromptBuilder.build_user_prompt(
        query="How do I manage high blood pressure?",
        rag_context="Context regarding hypertension diet",
        sources=["AHA Blood Pressure Guide"]
    )
    assert 'User Question: "How do I manage high blood pressure?"' in user_prompt
    assert "hypertension diet" in user_prompt
    assert MANDATORY_DISCLAIMER in user_prompt
