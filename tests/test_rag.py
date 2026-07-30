"""
Unit Tests for RAG Vector Store & Retrieval.
"""

import pytest
from src.rag.vector_store import MedicalVectorStore

@pytest.fixture
def vector_store():
    return MedicalVectorStore()

def test_vector_store_initialization(vector_store):
    assert len(vector_store.documents) > 0
    assert vector_store.tfidf_matrix is not None

def test_retrieval_symptoms(vector_store):
    results = vector_store.retrieve("fever and body ache remedies", top_k=2)
    assert len(results) > 0
    assert "doc" in results[0]
    assert "score" in results[0]
    assert results[0]["doc"]["domain"] in ["symptoms", "diseases"]

def test_retrieval_first_aid(vector_store):
    results = vector_store.retrieve("how to treat a minor burn at home", top_k=2)
    assert len(results) > 0
    assert "burn" in results[0]["doc"]["title"].lower()

def test_format_context(vector_store):
    results = vector_store.retrieve("diabetes nutrition", top_k=2)
    formatted_context, citations = vector_store.format_context_for_prompt(results)
    assert "Description:" in formatted_context
    assert len(citations) > 0
