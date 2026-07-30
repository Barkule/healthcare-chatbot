"""
Retrieval-Augmented Generation (RAG) Knowledge Base Vector Store.
Indexes verified medical knowledge using TF-IDF and Cosine Similarity.
"""

import json
import logging
import numpy as np
from typing import List, Dict, Any, Optional, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from src.config import MEDICAL_KB_PATH, RAG_CONFIDENCE_THRESHOLDS, TOP_K_RETRIEVAL

logger = logging.getLogger(__name__)

class MedicalVectorStore:
    """TF-IDF Vector Store for verified healthcare knowledge base retrieval."""

    def __init__(self, kb_path: str = str(MEDICAL_KB_PATH)):
        self.kb_path = kb_path
        self.documents: List[Dict[str, Any]] = []
        self.corpus: List[str] = []
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.tfidf_matrix = None
        self._load_and_index()

    def _load_and_index(self):
        """Loads medical knowledge base JSON and builds TF-IDF index."""
        try:
            with open(self.kb_path, 'r', encoding='utf-8') as f:
                self.documents = json.load(f)

            self.corpus = []
            for doc in self.documents:
                # Composite text for indexing: title + keywords + description + symptoms + recommendations
                keywords_str = " ".join(doc.get("keywords", []))
                symptoms_str = " ".join(doc.get("symptoms", []))
                recs_str = " ".join(doc.get("recommendations", []))
                
                composite_text = (
                    f"{doc['title']} {keywords_str} {doc['description']} "
                    f"{symptoms_str} {recs_str} {doc.get('preventive_tips', '')}"
                )
                self.corpus.append(composite_text)

            self.vectorizer = TfidfVectorizer(
                ngram_range=(1, 2),
                stop_words='english',
                sublinear_tf=True
            )
            self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)
            logger.info(f"RAG Vector Store initialized with {len(self.documents)} medical KB documents.")

        except Exception as e:
            logger.error(f"Error loading or indexing medical knowledge base: {e}")
            self.documents = []

    def retrieve(self, query: str, top_k: int = TOP_K_RETRIEVAL) -> List[Dict[str, Any]]:
        """
        Retrieves relevant medical documents matching query.
        
        Returns:
            List of dicts with keys: doc, score, confidence_level
        """
        if not self.vectorizer or self.tfidf_matrix is None or not self.documents:
            return []

        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()

        top_indices = np.argsort(similarities)[::-1][:top_k]

        results = []
        for idx in top_indices:
            score = float(similarities[idx])
            if score <= 0.0:
                continue

            if score >= RAG_CONFIDENCE_THRESHOLDS["HIGH"]:
                confidence = "HIGH"
            elif score >= RAG_CONFIDENCE_THRESHOLDS["MEDIUM"]:
                confidence = "MEDIUM"
            else:
                confidence = "LOW"

            doc = self.documents[idx]
            results.append({
                "doc": doc,
                "score": round(score, 4),
                "confidence_level": confidence
            })

        return results

    def format_context_for_prompt(self, retrieval_results: List[Dict[str, Any]]) -> Tuple[str, List[str]]:
        """
        Formats retrieved medical context into clean text string for LLM prompting.
        
        Returns:
            (formatted_context_str, source_citations_list)
        """
        if not retrieval_results:
            return "No specific medical document matched in knowledge base.", ["General Medical Best Practices"]

        context_blocks = []
        citations = set()

        for item in retrieval_results:
            doc = item["doc"]
            score = item["score"]
            conf = item["confidence_level"]
            
            block = (
                f"--- Medical Knowledge Entry: {doc['title']} (Relevance Score: {score}, Confidence: {conf}) ---\n"
                f"Domain: {doc.get('domain', 'N/A')}\n"
                f"Description: {doc['description']}\n"
                f"Key Symptoms: {', '.join(doc.get('symptoms', []))}\n"
                f"Evidence-based Recommendations: {'; '.join(doc.get('recommendations', []))}\n"
                f"When to see a Doctor: {doc.get('when_to_see_doctor', 'N/A')}\n"
                f"Preventive Care Tips: {doc.get('preventive_tips', 'N/A')}\n"
            )
            context_blocks.append(block)

            for src in doc.get("sources", []):
                citations.add(src)

        formatted_context = "\n".join(context_blocks)
        return formatted_context, sorted(list(citations))
