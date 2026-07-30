"""
Streamlit Web Application for MedAssist AI Healthcare Chatbot.
Provides an interactive, beautiful, and safety-guarded healthcare chat interface.
"""

import os
import streamlit as st
from src.config import (
    APP_NAME, VERSION, MANDATORY_DISCLAIMER, DEFAULT_LLM_PROVIDER
)
from src.guardrails.safety_engine import SafetyEngine
from src.rag.vector_store import MedicalVectorStore
from src.prompt.prompt_builder import PromptBuilder
from src.llm.llm_client import LLMClient
from src.memory.conversation import ConversationMemory

# Page configuration
st.set_page_config(
    page_title="MedAssist AI - Healthcare Guide",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling for premium medical UI with guaranteed contrast readability
st.markdown("""
<style>
    /* Main Header */
    .main-header {
        background: linear-gradient(135deg, #0E7490 0%, #1E3A8A 100%);
        padding: 24px;
        border-radius: 12px;
        color: #FFFFFF !important;
        margin-bottom: 20px;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2);
    }
    .main-header h1 {
        color: #FFFFFF !important;
        margin: 0;
        font-size: 2.2rem;
        font-weight: 700;
    }
    .main-header p {
        color: #E0F2FE !important;
        margin: 6px 0 0 0;
        font-size: 1.05rem;
    }
    
    /* Preset Quick Action Buttons & Action Buttons */
    div.stButton > button, [data-testid="stDownloadButton"] > button {
        border-radius: 20px !important;
        border: 1.5px solid #0284C7 !important;
        background-color: #1E293B !important;
        color: #FFFFFF !important;
        font-weight: 600 !important;
        padding: 6px 14px !important;
        width: 100% !important;
        transition: all 0.2s ease-in-out !important;
    }
    div.stButton > button:hover, [data-testid="stDownloadButton"] > button:hover {
        border-color: #38BDF8 !important;
        color: #FFFFFF !important;
        background-color: #0284C7 !important;
        box-shadow: 0 2px 8px rgba(2, 132, 199, 0.4) !important;
    }

    /* Input Fields & Selectboxes */
    [data-testid="stTextInput"] input {
        background-color: #1E293B !important;
        color: #F8FAFC !important;
        border: 1px solid #475569 !important;
        border-radius: 8px !important;
    }
    [data-testid="stSelectbox"] > div > div {
        background-color: #1E293B !important;
        color: #F8FAFC !important;
        border: 1px solid #475569 !important;
        border-radius: 8px !important;
    }

    /* Emergency Alert Banner */
    .emergency-box {
        background-color: #7F1D1D !important;
        border-left: 6px solid #EF4444 !important;
        padding: 16px !important;
        border-radius: 8px !important;
        margin-bottom: 15px !important;
    }
    .emergency-box, .emergency-box * {
        color: #FEF2F2 !important;
    }
    
    /* Disclaimer Footer Box - High Contrast Card */
    .disclaimer-box {
        background-color: #1E293B !important;
        border-left: 5px solid #F59E0B !important;
        border-top: 1px solid #334155 !important;
        border-right: 1px solid #334155 !important;
        border-bottom: 1px solid #334155 !important;
        padding: 14px 18px !important;
        border-radius: 8px !important;
        font-size: 0.9rem !important;
        margin-top: 20px !important;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.15) !important;
    }
    .disclaimer-box, .disclaimer-box *, .disclaimer-box p, .disclaimer-box span, .disclaimer-box strong {
        color: #F8FAFC !important;
    }
</style>
""", unsafe_allow_html=True)


# Initialize Session State Objects
if "memory" not in st.session_state:
    st.session_state.memory = ConversationMemory()

if "safety_engine" not in st.session_state:
    st.session_state.safety_engine = SafetyEngine()

if "vector_store" not in st.session_state:
    st.session_state.vector_store = MedicalVectorStore()

if "preset_query" not in st.session_state:
    st.session_state.preset_query = None


# Sidebar Navigation & Settings
with st.sidebar:
    st.image("https://img.icons8.com/color/96/medical-heart.png", width=64)
    st.title("MedAssist Settings")
    st.caption(f"Version {VERSION} | AI Healthcare Guide")
    st.markdown("---")

    # LLM Provider Selector
    st.subheader("🤖 LLM Provider Configuration")
    provider_choice = st.selectbox(
        "Select Provider",
        options=["auto", "gemini", "openai", "offline"],
        format_func=lambda x: {
            "auto": "⚡ Auto Select (Recommended)",
            "gemini": "Google Gemini",
            "openai": "OpenAI GPT",
            "offline": "🏠 Offline Intelligent Engine"
        }[x]
    )

    # API Keys Configuration
    st.markdown("##### API Key Settings (Optional)")
    gemini_key = st.text_input("Google Gemini API Key", type="password", help="Enter key or set GEMINI_API_KEY env var")
    openai_key = st.text_input("OpenAI API Key", type="password", help="Enter key or set OPENAI_API_KEY env var")

    if gemini_key:
        os.environ["GEMINI_API_KEY"] = gemini_key
    if openai_key:
        os.environ["OPENAI_API_KEY"] = openai_key

    st.markdown("---")
    st.subheader("📚 Medical RAG Knowledge Base")
    doc_count = len(st.session_state.vector_store.documents)
    st.success(f"Indexed Medical Documents: **{doc_count}** entries")
    st.caption("Domains: Symptoms, Diseases, Lifestyle, Nutrition, Preventive Care, First-Aid")

    st.markdown("---")
    st.subheader("📥 Export & Reset Session")
    
    col_exp1, col_exp2 = st.columns(2)
    with col_exp1:
        json_data = st.session_state.memory.export_as_json()
        st.download_button(
            "📄 Export JSON",
            data=json_data,
            file_name="medassist_chat_transcript.json",
            mime="application/json"
        )
    with col_exp2:
        md_data = st.session_state.memory.export_as_markdown()
        st.download_button(
            "📝 Export MD",
            data=md_data,
            file_name="medassist_chat_transcript.md",
            mime="text/markdown"
        )

    if st.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.memory.clear()
        st.rerun()


# Main Application Interface
st.markdown("""
<div class="main-header">
    <h1>🩺 MedAssist AI Healthcare Chatbot</h1>
    <p>Your interactive guide for symptoms, diseases, healthy lifestyle, nutrition, preventive care & first-aid guidance.</p>
</div>
""", unsafe_allow_html=True)


# Quick Action Preset Buttons
st.markdown("##### 💡 Quick Health Topics & Preset Queries:")
col1, col2, col3, col4, col5, col6 = st.columns(6)

with col1:
    if st.button("🩹 Minor Burn", help="First-aid steps for minor burn"):
        st.session_state.preset_query = "What is the first-aid treatment for a minor first-degree burn?"
with col2:
    if st.button("🥗 Diabetes Diet", help="Nutrition tips for Type 2 Diabetes"):
        st.session_state.preset_query = "What are healthy diet and nutrition recommendations for Type 2 Diabetes?"
with col3:
    if st.button("🫀 Heart Health", help="Preventive heart health & blood pressure"):
        st.session_state.preset_query = "What preventive measures help maintain healthy blood pressure?"
with col4:
    if st.button("💤 Sleep Hygiene", help="Improving sleep quality"):
        st.session_state.preset_query = "What are evidence-based sleep hygiene habits for better sleep?"
with col5:
    if st.button("🤒 Fever Care", help="Fever symptoms & care"):
        st.session_state.preset_query = "How should a fever be managed at home and when should a doctor be seen?"
with col6:
    if st.button("🫁 Asthma Care", help="Managing bronchial asthma"):
        st.session_state.preset_query = "What are effective lifestyle tips and trigger avoidance steps for bronchial asthma?"

st.markdown("---")


# Render Conversation History
for turn in st.session_state.memory.history:
    role = turn["role"]
    content = turn["content"]
    meta = turn.get("metadata", {})

    with st.chat_message(role, avatar="👤" if role == "user" else "🩺"):
        st.markdown(content)
        if role == "assistant" and "sources" in meta and meta["sources"]:
            with st.expander("📚 Referenced Medical Sources & Confidence"):
                st.write(f"**Provider Used:** {meta.get('provider', 'N/A')}")
                st.write("**Verified Sources:**")
                for src in meta["sources"]:
                    st.markdown(f"- {src}")


# Handle New User Input
user_input = st.chat_input("Ask a healthcare, symptom, lifestyle, or first-aid question...")

# Use preset query if button was clicked
if st.session_state.preset_query:
    user_input = st.session_state.preset_query
    st.session_state.preset_query = None

if user_input:
    # Append user message
    st.session_state.memory.add_message("user", user_input)
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_input)

    # Process via Assistant Pipeline
    with st.chat_message("assistant", avatar="🩺"):
        with st.spinner("Analyzing medical query & evaluating safety policies..."):
            
            # Step 1: Safety Guardrails Check
            is_blocked, guardrail_response, meta = st.session_state.safety_engine.evaluate_query(user_input)

            if is_blocked:
                st.markdown(guardrail_response)
                st.session_state.memory.add_message("assistant", guardrail_response, metadata=meta)
            else:
                # Step 2: RAG Knowledge Retrieval
                results = st.session_state.vector_store.retrieve(user_input, top_k=3)
                rag_context, sources = st.session_state.vector_store.format_context_for_prompt(results)

                # Step 3: Prompt Construction
                context_window = st.session_state.memory.get_context_window()
                user_prompt = PromptBuilder.build_user_prompt(
                    query=user_input,
                    rag_context=rag_context,
                    chat_history=context_window,
                    sources=sources
                )

                # Step 4: LLM Router Execution
                llm_client = LLMClient(preferred_provider=provider_choice)
                response_text, provider_used = llm_client.generate(
                    system_prompt=PromptBuilder.SYSTEM_ROLE_PROMPT,
                    user_prompt=user_prompt,
                    rag_context=rag_context,
                    retrieval_results=results
                )

                # Display Response
                st.markdown(response_text)

                if sources:
                    with st.expander("📚 Referenced Medical Sources & Confidence"):
                        st.write(f"**Provider Used:** {provider_used}")
                        st.write("**Verified Sources:**")
                        for src in sources:
                            st.markdown(f"- {src}")

                # Save turn to history
                st.session_state.memory.add_message(
                    "assistant",
                    response_text,
                    metadata={"provider": provider_used, "sources": sources}
                )


# Mandatory Footer Disclaimer
st.markdown(f"""
<div class="disclaimer-box">
    {MANDATORY_DISCLAIMER}
</div>
""", unsafe_allow_html=True)
