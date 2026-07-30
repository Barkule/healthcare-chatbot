# Logic Documentation - MedAssist AI Healthcare Chatbot

## 1. System Overview & Query Processing Pipeline
The **MedAssist AI Healthcare Chatbot** processes user queries through a multi-stage pipeline designed for safety, precision, and zero-downtime reliability:

1. **User Query Ingestion**: The user inputs a query or selects a quick action chip (e.g., "First Aid for Minor Burn").
2. **Safety & Guardrail Engine**: The query is evaluated against pre-LLM safety policies (Emergency 911 detector, Mental Health Crisis 988 lifeline, Medication/Dosage boundary, Non-health scope filter).
3. **RAG Knowledge Retrieval**: If safe, the query is converted into a TF-IDF vector and matched against 150+ verified medical documents across 6 categories (Symptoms, Diseases, Lifestyle, Nutrition, Preventive Care, First Aid).
4. **Prompt Construction**: RAG context, system persona directives ("MedAssist AI"), and conversation history are formatted into a grounded prompt.
5. **Universal LLM Generation**: The prompt is processed through a priority router (Google Gemini ➔ OpenAI ➔ Offline Intelligent Engine).
6. **Response Rendering & Citation**: The structured response is displayed with confidence badges, collapsible source citations, and mandatory medical disclaimers.

---

## 2. Prompt Customization & Engineering Strategy
The prompt engine utilizes strict clinical grounding:
- **Role Definition**: "MedAssist AI Healthcare Guide" - empathetic, objective, evidence-based.
- **Strict Boundaries**: Expressly forbids declaring medical diagnoses or prescribing drug dosages.
- **Output Template**: Standardizes responses into Overview ➔ Evidence-based Recommendations ➔ Lifestyle/Preventive Care ➔ When to See a Doctor ➔ Mandatory Disclaimer.

---

## 3. Response Generation & RAG Context Engine
- **Medical KB**: 150+ structured JSON entries derived from public CDC, WHO, and NIH guidelines.
- **TF-IDF & Cosine Similarity**: Fast, zero-dependency sub-millisecond retrieval.
- **Confidence Scoring**: High (>0.50), Medium (0.25-0.50), Low (<0.25).
- **Offline Fallback Engine**: Formats RAG knowledge into structured answers if external LLM APIs are unreachable.

---

## 4. Safety Measures, Guardrails & Disclaimers
- **Tier 1 (Red-Flag Emergency)**: Detects chest pain, stroke, severe bleeding, anaphylaxis ➔ Immediately directs to 911 / emergency services.
- **Tier 2 (Mental Health Crisis)**: Detects self-harm keywords ➔ Immediately provides 988 Suicide & Crisis Lifeline numbers.
- **Tier 3 (Prescription Boundary)**: Detects drug dosage queries ➔ Warns that AI cannot prescribe medication.
- **Tier 4 (Domain Filter)**: Redirects non-health questions back to healthcare topics.
- **Mandatory Disclaimer**: Appended to every healthcare response.

---

## 5. Development Assumptions & Future Enhancements
- **Assumptions**: Users seek general health education; AI does not replace a licensed medical practitioner.
- **Future Enhancements**: Multi-lingual support (Spanish/Hindi), speech-to-text input, FHIR EHR integration.
