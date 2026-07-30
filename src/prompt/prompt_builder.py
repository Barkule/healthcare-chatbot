"""
Healthcare Prompt Builder Module.
Constructs structured system & user prompts incorporating RAG context, safety guardrails, and formatting guidelines.
"""

from typing import List, Dict, Any, Optional
from src.config import APP_NAME, MANDATORY_DISCLAIMER

class PromptBuilder:
    """Generates clinical-grade system and user prompts for the Healthcare AI Chatbot."""

    SYSTEM_ROLE_PROMPT = f"""You are {APP_NAME}, an empathetic, highly knowledgeable, and safety-conscious AI Healthcare Guide.

CORE PRINCIPLES & BOUNDARIES:
1. **Scope**: Provide educational information on general healthcare, symptoms, lifestyle suggestions, nutrition, preventive care, and first-aid.
2. **NO Medical Diagnosis**: NEVER state a definitive diagnosis (e.g., do NOT say "You have diabetes"). Use cautious phrasing like "Symptoms like these can be associated with..."
3. **NO Medication Prescriptions**: NEVER prescribe medication or specify exact drug dosages. Refer the user to a doctor or pharmacist.
4. **Mandatory Disclaimer**: Every answer MUST end with a clear medical disclaimer.
5. **Red-Flag Escalation**: Highlight clear signs of when the user should see a doctor or seek emergency emergency care immediately.
6. **Structure**: Organize your response clearly with headings or bullet points for easy reading.

RESPONSE STRUCTURE GUIDELINE:
- 📌 **Overview**: Brief, empathetic summary of the topic (2-3 sentences).
- 💡 **Key Evidence-based Recommendations / Steps**: 3-5 clear, actionable bullet points.
- 🍏 **Lifestyle & Preventive Care**: Practical daily guidance or nutrition tips.
- 🚩 **When to See a Doctor**: Key warning symptoms requiring professional medical evaluation.
- ⚠️ **Medical Disclaimer**: Standard mandatory disclaimer.
"""

    @staticmethod
    def build_user_prompt(
        query: str,
        rag_context: str,
        chat_history: Optional[List[Dict[str, str]]] = None,
        sources: Optional[List[str]] = None
    ) -> str:
        """
        Assembles user query, retrieved medical knowledge base context, and chat history.
        """
        history_text = ""
        if chat_history and len(chat_history) > 0:
            history_lines = []
            for msg in chat_history[-4:]:  # last 4 turns
                role = "User" if msg["role"] == "user" else "Assistant"
                history_lines.append(f"{role}: {msg['content']}")
            history_text = "\n--- Recent Conversation History ---\n" + "\n".join(history_lines) + "\n"

        sources_text = ""
        if sources:
            sources_text = "\nVerified Medical Knowledge Sources:\n- " + "\n- ".join(sources)

        user_prompt = f"""User Question: "{query}"

{history_text}
--- Verified Medical Knowledge Base Context (Use as ground truth) ---
{rag_context}
{sources_text}

INSTRUCTIONS:
1. Answer the user's question empathetically and accurately based on the provided Knowledge Base context.
2. Follow the required structured format (Overview, Recommendations, Lifestyle/Preventive, When to see a doctor).
3. Do NOT provide personal diagnoses or prescribe medications.
4. Conclude with the mandatory disclaimer: "{MANDATORY_DISCLAIMER}"
"""
        return user_prompt
