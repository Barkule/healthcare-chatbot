"""
Universal LLM Provider Client with Fallback & Retry Logic.
Supports Google Gemini, OpenAI, and a built-in Offline Intelligent Medical Engine fallback.
"""

import os
import time
import logging
from typing import Dict, Any, List, Optional, Tuple
from src.config import (
    DEFAULT_LLM_PROVIDER,
    GEMINI_MODEL,
    OPENAI_MODEL,
    MAX_TOKENS,
    TEMPERATURE,
    TIMEOUT_SECONDS,
    MAX_RETRIES,
    MANDATORY_DISCLAIMER
)

logger = logging.getLogger(__name__)

# Try importing SDKs gracefully
try:
    import google.generativeai as genai
    HAS_GEMINI_SDK = True
except ImportError:
    HAS_GEMINI_SDK = False

try:
    import openai
    HAS_OPENAI_SDK = True
except ImportError:
    HAS_OPENAI_SDK = False


class OfflineMedicalEngine:
    """Intelligent Offline Medical Response Generator when external APIs are unavailable."""

    @staticmethod
    def generate_response(query: str, rag_context: str, retrieval_results: List[Dict[str, Any]]) -> str:
        """Generates a structured medical response offline using RAG context."""
        if not retrieval_results:
            return (
                "📌 **Overview**\n"
                "Thank you for reaching out to MedAssist. Your question touches on general wellness and healthcare. "
                "While I don't have a specific match in my current medical reference index for your exact query, maintaining "
                "overall health involves balanced nutrition, regular physical activity, adequate hydration, and adequate sleep.\n\n"
                "💡 **General Recommendations**\n"
                "- Maintain a consistent daily routine with 7-9 hours of sleep.\n"
                "- Eat a balanced diet rich in whole grains, vegetables, and lean proteins.\n"
                "- Stay hydrated by drinking water regularly throughout the day.\n"
                "- Engage in 150 minutes of moderate aerobic exercise per week.\n\n"
                "🚩 **When to See a Doctor**\n"
                "- If you experience persistent, unexplained, or worsening symptoms, consult a primary care physician.\n\n"
                f"{MANDATORY_DISCLAIMER}"
            )

        top_doc = retrieval_results[0]["doc"]
        title = top_doc.get("title", "Healthcare Overview")
        desc = top_doc.get("description", "")
        recs = top_doc.get("recommendations", [])
        when_doc = top_doc.get("when_to_see_doctor", "")
        prev_tips = top_doc.get("preventive_tips", "")
        sources = top_doc.get("sources", ["Verified Medical Guidelines"])

        recs_formatted = "\n".join([f"- {r}" for r in recs]) if recs else "- Follow standard medical guidelines."
        sources_formatted = "\n".join([f"- {s}" for s in sources])

        response = (
            f"📌 **Overview: {title}**\n"
            f"{desc}\n\n"
            f"💡 **Key Evidence-Based Guidance & Action Steps**\n"
            f"{recs_formatted}\n\n"
            f"🍏 **Lifestyle & Preventive Care**\n"
            f"{prev_tips}\n\n"
            f"🚩 **When to See a Doctor**\n"
            f"{when_doc}\n\n"
            f"📚 **Referenced Sources**\n"
            f"{sources_formatted}\n\n"
            f"{MANDATORY_DISCLAIMER}"
        )
        return response


class LLMClient:
    """Unified LLM Client supporting Gemini, OpenAI, and Offline Fallback Engine."""

    def __init__(
        self,
        gemini_api_key: Optional[str] = None,
        openai_api_key: Optional[str] = None,
        preferred_provider: str = DEFAULT_LLM_PROVIDER
    ):
        self.gemini_api_key = gemini_api_key or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")
        self.openai_api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        self.preferred_provider = preferred_provider

        # Setup Gemini SDK if key present
        if self.gemini_api_key and HAS_GEMINI_SDK:
            try:
                genai.configure(api_key=self.gemini_api_key)
                logger.info("Google Gemini SDK configured successfully.")
            except Exception as e:
                logger.error(f"Failed to configure Gemini SDK: {e}")

    def generate(
        self,
        system_prompt: str,
        user_prompt: str,
        rag_context: str,
        retrieval_results: List[Dict[str, Any]]
    ) -> Tuple[str, str]:
        """
        Executes LLM generation through priority fallback chain.
        Returns: (response_text, provider_used)
        """
        # Determine execution priority
        if self.preferred_provider == "gemini":
            providers = ["gemini", "openai", "offline"]
        elif self.preferred_provider == "openai":
            providers = ["openai", "gemini", "offline"]
        elif self.preferred_provider == "offline":
            providers = ["offline"]
        else:  # 'auto'
            providers = ["gemini", "openai", "offline"]

        for provider in providers:
            if provider == "gemini" and self.gemini_api_key and HAS_GEMINI_SDK:
                response = self._call_gemini_with_retry(system_prompt, user_prompt)
                if response:
                    return response, "Google Gemini"

            elif provider == "openai" and self.openai_api_key and HAS_OPENAI_SDK:
                response = self._call_openai_with_retry(system_prompt, user_prompt)
                if response:
                    return response, "OpenAI GPT"

            elif provider == "offline":
                logger.info("Using Offline Intelligent Medical Engine fallback.")
                response = OfflineMedicalEngine.generate_response(user_prompt, rag_context, retrieval_results)
                return response, "Offline Medical Engine"

        # Universal fallback if all else fails
        response = OfflineMedicalEngine.generate_response(user_prompt, rag_context, retrieval_results)
        return response, "Offline Fallback"

    def _call_gemini_with_retry(self, system_prompt: str, user_prompt: str) -> Optional[str]:
        """Calls Google Gemini API with exponential backoff retry across model variants."""
        candidate_models = [GEMINI_MODEL, "gemini-2.5-flash", "gemini-2.0-flash", "gemini-flash-latest"]
        # Deduplicate preserving order
        candidate_models = list(dict.fromkeys(candidate_models))

        for model_name in candidate_models:
            for attempt in range(1, MAX_RETRIES + 1):
                try:
                    model = genai.GenerativeModel(
                        model_name=model_name,
                        system_instruction=system_prompt
                    )
                    response = model.generate_content(
                        user_prompt,
                        generation_config=genai.types.GenerationConfig(
                            temperature=TEMPERATURE,
                            max_output_tokens=MAX_TOKENS,
                            )
                    )
                    if response and response.text:
                        return response.text
                except Exception as e:
                    logger.warning(f"Gemini API ({model_name}) attempt {attempt}/{MAX_RETRIES} failed: {e}")
                    time.sleep(1.5 ** attempt)
        return None

    def _call_openai_with_retry(self, system_prompt: str, user_prompt: str) -> Optional[str]:
        """Calls OpenAI API with exponential backoff retry."""
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                client = openai.OpenAI(api_key=self.openai_api_key)
                response = client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt}
                    ],
                    temperature=TEMPERATURE,
                    max_tokens=MAX_TOKENS,
                    timeout=TIMEOUT_SECONDS
                )
                if response.choices and response.choices[0].message.content:
                    return response.choices[0].message.content
            except Exception as e:
                logger.warning(f"OpenAI API attempt {attempt}/{MAX_RETRIES} failed: {e}")
                time.sleep(1.5 ** attempt)
        return None
