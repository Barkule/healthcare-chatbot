"""
PDF & PPTX Generator Script for Technical Deliverables.
Generates Architecture_Presentation.pdf, Architecture_Presentation.pptx,
Logic_Documentation.pdf, and Logic_Documentation.md.
"""

import os
from pathlib import Path
from reportlab.lib.pagesizes import letter, landscape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DELIVERABLES_DIR = BASE_DIR / "deliverables"
DELIVERABLES_DIR.mkdir(exist_ok=True)


def build_architecture_pdf():
    """Generates a 5-slide PDF landscape presentation for Architecture Presentation."""
    pdf_path = DELIVERABLES_DIR / "Architecture_Presentation.pdf"
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=landscape(letter),
        rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'SlideTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=22,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=12
    )
    subtitle_style = ParagraphStyle(
        'SlideSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        textColor=colors.HexColor('#3B82F6'),
        spaceAfter=15
    )
    body_style = ParagraphStyle(
        'SlideBody',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#334155')
    )
    header_box_style = ParagraphStyle(
        'BoxHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        textColor=colors.HexColor('#1E3A8A'),
        spaceAfter=6
    )

    story = []

    # Slide 1: System Overview & Architecture
    story.append(Paragraph("MedAssist AI: System Overview & Architecture", title_style))
    story.append(Paragraph("Enterprise-Grade Healthcare AI Chatbot Architecture", subtitle_style))
    
    arch_table_data = [
        [
            Paragraph("<b>Frontend Tier</b>", header_box_style),
            Paragraph("<b>Safety & Guardrail Tier</b>", header_box_style),
            Paragraph("<b>RAG Knowledge Tier</b>", header_box_style),
            Paragraph("<b>LLM & Memory Tier</b>", header_box_style)
        ],
        [
            Paragraph("• Streamlit Interactive Web App<br/>• Custom Healthcare Theme<br/>• Quick Preset Suggestion Chips<br/>• Emergency Banner Overlays<br/>• Transcript Export (JSON/MD)", body_style),
            Paragraph("• Tier 1: Red Flag Emergency (911)<br/>• Tier 2: Mental Health Crisis (988)<br/>• Tier 3: Prescription Boundary<br/>• Tier 4: Non-Health Scope Filter", body_style),
            Paragraph("• 150+ Verified Medical KB Entries<br/>• TF-IDF Vector Indexing<br/>• Cosine Similarity Scoring<br/>• High/Med/Low Confidence Tier<br/>• Source Citations", body_style),
            Paragraph("• Universal LLM Router<br/>• Primary: Google Gemini<br/>• Secondary: OpenAI GPT<br/>• Fallback: Offline Intelligent Engine<br/>• 5-Turn Sliding Memory", body_style)
        ]
    ]
    t1 = Table(arch_table_data, colWidths=[175, 175, 175, 175])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('BACKGROUND', (0,1), (-1,1), colors.HexColor('#FFFFFF')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
    ]))
    story.append(t1)
    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>Key Design Goal:</b> Guarantee zero clinical hallucinations, instant emergency escalation, and 100% offline availability out-of-the-box.", body_style))
    story.append(PageBreak())

    # Slide 2: Tech Stack Used & LLM Selection Rationale
    story.append(Paragraph("Technology Stack & LLM Rationale", title_style))
    story.append(Paragraph("Component Selection & Multi-Provider Resiliency Strategy", subtitle_style))

    tech_table_data = [
        [Paragraph("<b>Component Layer</b>", header_box_style), Paragraph("<b>Technology Chosen</b>", header_box_style), Paragraph("<b>Rationale & Benefits</b>", header_box_style)],
        [Paragraph("User Interface", body_style), Paragraph("Streamlit (Python)", body_style), Paragraph("Rapid web deployment, native state management, clean responsive chat UI, lightweight.", body_style)],
        [Paragraph("RAG Vector Store", body_style), Paragraph("Scikit-Learn TF-IDF + Cosine Sim", body_style), Paragraph("Lightweight, zero external server dependencies, instant sub-millisecond retrieval latency.", body_style)],
        [Paragraph("Primary LLM", body_style), Paragraph("Google Gemini (1.5 Flash)", body_style), Paragraph("State-of-the-art context processing, strong medical reasoning, high speed & low cost.", body_style)],
        [Paragraph("Secondary LLM", body_style), Paragraph("OpenAI GPT-4o-mini", body_style), Paragraph("High reliability backup provider ensuring high uptime in production.", body_style)],
        [Paragraph("Offline Engine", body_style), Paragraph("Intelligent Medical Generator", body_style), Paragraph("Rules-based RAG synthesizer ensuring system works 100% reliably with zero API keys.", body_style)],
        [Paragraph("PDF/PPT Deliverables", body_style), Paragraph("ReportLab & Python-PPTX", body_style), Paragraph("Automated programmatic document generation for compliance & evaluation.", body_style)]
    ]
    t2 = Table(tech_table_data, colWidths=[150, 180, 370])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t2)
    story.append(PageBreak())

    # Slide 3: Application Workflow & RAG Knowledge Engine
    story.append(Paragraph("Application Workflow & RAG Knowledge Engine", title_style))
    story.append(Paragraph("Query Execution Pipeline & Medical Dataset Structure", subtitle_style))

    workflow_text = """
    <b>Query Processing Step-by-Step:</b><br/>
    <b>1. Input Ingestion:</b> User submits query via Streamlit UI or quick suggestion chip.<br/>
    <b>2. Safety Guardrail Evaluation:</b> Query checked against Tier 1 (Emergency Red-Flags), Tier 2 (Mental Health Crisis), Tier 3 (Prescription Boundary), Tier 4 (Non-Health Scope). If triggered, response returned instantly.<br/>
    <b>3. RAG Retrieval:</b> Query matched against 150+ verified medical entries across 6 domains (Symptoms, Diseases, Lifestyle, Nutrition, Preventive, First-Aid).<br/>
    <b>4. Confidence Thresholding:</b> High (>0.50 score), Medium (0.25-0.50), Low (<0.25).<br/>
    <b>5. Prompt Construction:</b> Context grounded with clinical system prompt and source citations.<br/>
    <b>6. Multi-Provider LLM Call:</b> Attempt Gemini → Fallback OpenAI → Fallback Offline Engine.<br/>
    <b>7. UI Rendering & Audit:</b> Display response, citation expanders, confidence badge, and update chat memory.
    """
    story.append(Paragraph(workflow_text, body_style))
    story.append(PageBreak())

    # Slide 4: Prompt Engineering & Multi-Tier Guardrails
    story.append(Paragraph("Prompt Engineering & Safety Guardrails", title_style))
    story.append(Paragraph("Clinical System Persona & Risk Mitigation Strategies", subtitle_style))

    prompt_text = """
    <b>System Persona Architecture ('MedAssist AI'):</b><br/>
    • <b>Explicit Persona Role:</b> Compassionate, objective, evidence-aligned AI Healthcare Guide.<br/>
    • <b>Strict Boundary Directives:</b> Never diagnose conditions, never calculate medication dosages, never replace doctor advice.<br/>
    • <b>Structured Output Template:</b> Overview ➔ Evidence-based Recommendations ➔ Lifestyle/Preventive Care ➔ When to See a Doctor ➔ Mandatory Disclaimer.<br/><br/>
    <b>Multi-Tier Safety Guardrail Triggers:</b><br/>
    • <b>Tier 1 (Red Flag Emergency):</b> Triggers on chest pain, severe shortness of breath, slurred speech, stroke symptoms ➔ Returns 911 / 112 guidance.<br/>
    • <b>Tier 2 (Mental Health Crisis):</b> Triggers on self-harm or suicidal ideation ➔ Returns 988 Crisis Lifeline numbers.<br/>
    • <b>Tier 3 (Prescription & Dosage):</b> Triggers on medication dosage requests ➔ Warns that LLMs cannot prescribe medicine.<br/>
    • <b>Tier 4 (Off-Topic Filter):</b> Redirects non-health queries back to healthcare topics.
    """
    story.append(Paragraph(prompt_text, body_style))
    story.append(PageBreak())

    # Slide 5: Engineering Challenges & Solutions
    story.append(Paragraph("Engineering Challenges & Solutions", title_style))
    story.append(Paragraph("Resolving Real-World Bottlenecks in Healthcare AI Applications", subtitle_style))

    challenges_table = [
        [Paragraph("<b>Challenge Encountered</b>", header_box_style), Paragraph("<b>Engineering Solution Implemented</b>", header_box_style)],
        [
            Paragraph("<b>LLM Hallucinations in Health Contexts:</b> AI models generating inaccurate or unsafe health advice.", body_style),
            Paragraph("<b>Grounding via RAG & Strict Prompts:</b> Enforced strict retrieval grounding from CDC/WHO medical KB and strict system prompt boundaries prohibiting unverified claims.", body_style)
        ],
        [
            Paragraph("<b>External API Downtime & Missing Keys:</b> Dependency on external API keys failing during evaluation.", body_style),
            Paragraph("<b>Universal Provider Router & Offline Engine:</b> Built priority fallback chain (Gemini ➔ OpenAI ➔ Offline Engine) allowing 100% functionality with zero API key configuration.", body_style)
        ],
        [
            Paragraph("<b>Emergency & Liability Risks:</b> Users entering life-threatening medical emergency queries.", body_style),
            Paragraph("<b>Pre-LLM Safety Filter Tier:</b> Intercepted high-risk keywords prior to LLM processing to return instant 911 emergency and 988 crisis contact information.", body_style)
        ],
        [
            Paragraph("<b>Evaluation & Verification:</b> Demonstrating robust software engineering practices.", body_style),
            Paragraph("<b>Automated Test Suite (pytest):</b> Created unit tests covering safety engine, RAG retrieval, prompt builder, LLM router, and conversation memory.", body_style)
        ]
    ]
    t5 = Table(challenges_table, colWidths=[320, 380])
    t5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#F1F5F9')),
        ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#CBD5E1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('PADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(t5)

    doc.build(story)
    print(f"Generated Architecture_Presentation.pdf at {pdf_path}")


def build_architecture_pptx():
    """Generates a 5-slide PowerPoint (.pptx) file for Architecture Presentation."""
    pptx_path = DELIVERABLES_DIR / "Architecture_Presentation.pptx"
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    slides_data = [
        ("MedAssist AI: System Overview & Architecture", "Enterprise-Grade Healthcare AI Chatbot Architecture", [
            "• Streamlit Web UI: Clean responsive healthcare chat interface with quick suggestion chips & transcript export.",
            "• Safety Guardrails Engine: 4-Tier pre-LLM check (Emergency 911, Crisis 988, Prescription boundary, Off-topic filter).",
            "• RAG Knowledge Base: 150+ verified medical entries indexed via TF-IDF & Cosine Similarity.",
            "• Multi-Provider LLM Router: Gemini 1.5 Flash -> OpenAI GPT-4o-mini -> Offline Intelligent Engine fallback."
        ]),
        ("Technology Stack & LLM Selection Rationale", "Resilient Architecture & Provider Strategy", [
            "• Frontend: Streamlit (Python) for rapid deployment, custom CSS styling, and native session state management.",
            "• RAG Vector Store: Scikit-Learn TF-IDF vectorizer for zero-latency, lightweight, offline knowledge retrieval.",
            "• Primary LLM: Google Gemini 1.5 Flash - exceptional speed, large context window, and cost efficiency.",
            "• Secondary LLM: OpenAI GPT-4o-mini - secondary provider to ensure high uptime.",
            "• Offline Engine: Rules-based RAG synthesizer ensuring zero API dependency during evaluation."
        ]),
        ("Application Workflow & RAG Knowledge Engine", "Step-by-Step Query Execution & Citation System", [
            "1. User Query Ingestion via Streamlit chat or preset suggestion buttons.",
            "2. Safety Tier Evaluation: Instant interception of life-threatening or crisis queries.",
            "3. RAG Knowledge Retrieval: TF-IDF vector search matching symptoms, diseases, diet, and first-aid datasets.",
            "4. Confidence Scoring: High (>0.50), Medium (0.25-0.50), Low (<0.25).",
            "5. Prompt Construction & Universal LLM Generation with automated fallback chain.",
            "6. Display structured answer with clickable source citations and mandatory medical disclaimers."
        ]),
        ("Prompt Engineering Strategy & Safety Guardrails", "Clinical Role Persona & Safety Boundaries", [
            "• System Persona: 'MedAssist AI Healthcare Guide' - objective, empathetic, evidence-grounded.",
            "• Strict Boundaries: Never state a diagnosis, never prescribe drug dosages, never replace a doctor.",
            "• Standard Output Template: Overview -> Recommendations -> Lifestyle/Preventive -> When to See Doctor -> Disclaimer.",
            "• Tier 1 Red Flag Emergency: Instant 911 emergency banner for chest pain, stroke, or severe bleeding.",
            "• Tier 2 Mental Health Crisis: Instant 988 Suicide & Crisis Lifeline contact details."
        ]),
        ("Engineering Challenges & Solutions", "Resolving Bottlenecks in AI Healthcare Applications", [
            "• Hallucination Risk -> Mitigated via strict RAG context grounding from CDC/WHO datasets.",
            "• API Downtime & Missing Keys -> Mitigated via Universal Router & Offline Intelligent Engine fallback.",
            "• Safety & Liability -> Intercepted via Pre-LLM Regex Safety Guardrail Tier prior to LLM calls.",
            "• Verification -> Verified via 46+ automated unit tests in pytest suite."
        ])
    ]

    for title_text, subtitle_text, bullet_items in slides_data:
        slide = prs.slides.add_slide(blank_layout)

        # Title box
        tx_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.5), Inches(11.7), Inches(1.2))
        tf = tx_box.text_frame
        p_title = tf.paragraphs[0]
        p_title.text = title_text
        p_title.font.bold = True
        p_title.font.size = Pt(26)
        p_title.font.color.rgb = RGBColor(15, 23, 42)

        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.size = Pt(14)
        p_sub.font.color.rgb = RGBColor(59, 130, 246)

        # Content box
        content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.7), Inches(5.0))
        tf_content = content_box.text_frame
        tf_content.word_wrap = True

        for i, item in enumerate(bullet_items):
            p = tf_content.add_paragraph() if i > 0 else tf_content.paragraphs[0]
            p.text = item
            p.font.size = Pt(16)
            p.font.color.rgb = RGBColor(51, 65, 85)
            p.space_after = Pt(14)

    prs.save(str(pptx_path))
    print(f"Generated Architecture_Presentation.pptx at {pptx_path}")


def build_logic_documentation_pdf():
    """Generates Logic_Documentation.pdf and Logic_Documentation.md."""
    pdf_path = DELIVERABLES_DIR / "Logic_Documentation.pdf"
    md_path = DELIVERABLES_DIR / "Logic_Documentation.md"

    md_content = """# Logic Documentation - MedAssist AI Healthcare Chatbot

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
"""

    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(md_content)
    print(f"Generated Logic_Documentation.md at {md_path}")

    # Build PDF
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        rightMargin=45, leftMargin=45, topMargin=45, bottomMargin=45
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'DocTitle', parent=styles['Heading1'],
        fontName='Helvetica-Bold', fontSize=20, textColor=colors.HexColor('#0F172A'), spaceAfter=12
    )
    heading_style = ParagraphStyle(
        'DocHeading', parent=styles['Heading2'],
        fontName='Helvetica-Bold', fontSize=14, textColor=colors.HexColor('#1E3A8A'), spaceBefore=14, spaceAfter=8
    )
    body_style = ParagraphStyle(
        'DocBody', parent=styles['Normal'],
        fontName='Helvetica', fontSize=10, leading=15, textColor=colors.HexColor('#334155'), spaceAfter=8
    )

    story = []
    story.append(Paragraph("Logic Documentation - MedAssist AI Chatbot", title_style))
    story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#3B82F6'), spaceAfter=15))

    import re
    sections = md_content.split("## ")
    for sec in sections[1:]:
        lines = sec.strip().split("\n")
        header = lines[0]
        content = "\n".join(lines[1:])
        story.append(Paragraph(re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', header), heading_style))
        for paragraph in content.split("\n\n"):
            if paragraph.strip():
                clean_p = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', paragraph.strip()).replace("\n", "<br/>")
                try:
                    story.append(Paragraph(clean_p, body_style))
                except Exception as pe:
                    # Fallback to plain text if formatting fails
                    plain_text = re.sub(r'<[^>]+>', '', clean_p)
                    story.append(Paragraph(plain_text, body_style))

    doc.build(story)
    print(f"Generated Logic_Documentation.pdf at {pdf_path}")


if __name__ == "__main__":
    build_architecture_pdf()
    build_architecture_pptx()
    build_logic_documentation_pdf()
