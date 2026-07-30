"""
Unit Tests for LLM Client & Fallback Engine.
"""

from src.llm.llm_client import LLMClient, OfflineMedicalEngine

def test_offline_engine_generation():
    retrieval_mock = [{
        "doc": {
            "title": "Fever Management",
            "description": "Fever is an elevated body temperature.",
            "recommendations": ["Rest", "Drink fluids"],
            "when_to_see_doctor": "Fever > 103F",
            "preventive_tips": "Wash hands",
            "sources": ["CDC Fever Guide"]
        }
    }]
    resp = OfflineMedicalEngine.generate_response("fever help", "context", retrieval_mock)
    assert "Fever Management" in resp
    assert "Rest" in resp
    assert "Medical Disclaimer" in resp

def test_llm_client_fallback_mode():
    client = LLMClient(preferred_provider="offline")
    response, provider = client.generate("system prompt", "user query", "rag context", [])
    assert provider == "Offline Medical Engine"
    assert "Medical Disclaimer" in response
