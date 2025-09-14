from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import ListFlowable, ListItem

# File path
pdf_path = "Cyberbullying_Project_3Layered_Updated.pdf" # Modified path for easier local saving

# Create document
doc = SimpleDocTemplate(pdf_path, pagesize=A4, title="Cyberbullying Detection Multi-Layer AI")

# Styles
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="TitleStyle", fontSize=14, leading=16, spaceAfter=12, fontName="Helvetica-Bold"))
styles.add(ParagraphStyle(name="SubtitleStyle", fontSize=12, leading=14, spaceAfter=10, fontName="Helvetica-Bold"))
styles.add(ParagraphStyle(name="BodyStyle", fontSize=10, leading=13))

# Content
story = []

# Title
story.append(Paragraph("AI & LLMs for Combating Cyberbullying in Kenya", styles["TitleStyle"]))
story.append(Spacer(1, 12))

# Intro / Description
intro_text = (
    "This project leverages Artificial Intelligence (AI) and Large Language Models (LLMs) to proactively "
    "detect and mitigate cyberbullying and online harassment expressed in Swahili, Sheng, and major Kenyan "
    "mother tongues, with a primary focus on protecting women and girls in digital spaces. By embedding "
    "Safety by Design (SbD) principles, the solution creates safer and more inclusive online environments "
    "where women can participate freely, without fear of harassment or intimidation."
)
story.append(Paragraph(intro_text, styles["BodyStyle"]))
story.append(Spacer(1, 12))

# Challenge
story.append(Paragraph("Challenge", styles["SubtitleStyle"]))
challenge_text = (
    "Current cyberbullying detection often follows a monolithic approach, relying primarily on English-language "
    "datasets and simple keyword filters. Most AI moderation tools fail to capture harmful content expressed "
    "in Kenyan local dialects, Sheng, or culturally nuanced slang. As a result, women and girls remain highly "
    "vulnerable to cyberbullying, harassment, and psychological harm. Manual reporting mechanisms are slow "
    "and reactive, leaving critical gaps in online safety."
)
story.append(Paragraph(challenge_text, styles["BodyStyle"]))
story.append(Spacer(1, 12))

# Solution
story.append(Paragraph("Solution: A Three-Layered AI Approach", styles["SubtitleStyle"]))
solution_text = (
    "Our solution applies a robust, multi-layered detection framework:\n"
    "1. Lexicon-Based Detection: Captures explicit harmful and abusive words in Swahili, Sheng, and local dialects.\n"
    "2. Vector Embeddings & Retrieval-Augmented Generation (RAG): Trains AI models on harmful and non-harmful text. "
    "Vector embeddings detect contextually harmful phrases, including subtle harassment beyond surface keywords.\n"
    "3. Open-Source AI Models: State-of-the-art toxicity classifiers detect patterns that lexicon or vectors might miss.\n\n"
    "This layered design ensures redundancy and higher accuracy: if one layer misses harmful content, others capture it."
)
story.append(Paragraph(solution_text, styles["BodyStyle"]))
story.append(Spacer(1, 12))

# Impact
story.append(Paragraph("Impact", styles["SubtitleStyle"]))
impact_text = (
    "• Protects women and girls from cyberbullying and harassment in online spaces.\n"
    "• Enhances fairness and inclusivity by accounting for local languages and cultural expressions.\n"
    "• Provides proactive detection and early intervention to limit harmful content spread.\n"
    "• Builds trust in digital platforms, empowering safe participation."
)
story.append(Paragraph(impact_text, styles["BodyStyle"]))
story.append(Spacer(1, 12))

# Sustainability
story.append(Paragraph("Sustainability", styles["SubtitleStyle"]))
sustainability_text = (
    "• Automated Data Collection: Scripts scrape harmful and non-harmful content from activist accounts and public forums.\n"
    "• AI-Human Hybrid Annotation: AI pre-labels content, reducing cognitive burden, while humans validate complex cases.\n"
    "• Automated Model Retraining: Orchestrators retrain models as new data is collected, updating lexicons and embeddings.\n"
    "• Ethical Guardrails: Protect annotators, uphold privacy, and ensure secure handling of sensitive data."
)
story.append(Paragraph(sustainability_text, styles["BodyStyle"]))
story.append(Spacer(1, 12))

# Potential Impact & Scalability
story.append(Paragraph("Potential Impact and Scalability", styles["SubtitleStyle"]))
scalability_text = (
    "Effectiveness:\n"
    "- The three-layered approach reduces false negatives and captures nuanced harassment.\n"
    "Scalability:\n"
    "- Modular design allows integration across social media platforms and adaptation to other African languages.\n"
    "Sustainability:\n"
    "- Automated data collection and retraining ensures continued relevance against evolving cyberbullying trends."
)
story.append(Paragraph(scalability_text, styles["BodyStyle"]))
story.append(Spacer(1, 12))

# Safety by Design Features
story.append(Paragraph("Safety by Design (SbD) Features", styles["SubtitleStyle"]))

sbd_bullets = [
    "Proactivity: Early detection of harmful content.",
    "User Empowerment: Reporting tools and feedback mechanisms.",
    "Inclusivity: Multilingual and culturally aware detection.",
    "Accountability: Transparent audits and explainable AI outputs.",
    "Privacy & Security: Secure handling of user data."
]


bullet_items = [
    ListItem(Paragraph(point, styles["BodyStyle"]), leftIndent=10, bulletColor='black')
    for point in sbd_bullets
]

story.append(ListFlowable(bullet_items, bulletType='bullet', start='•', leftIndent=20))
story.append(Spacer(1, 12))

# Lessons Learned
story.append(Paragraph("Lessons Learned", styles["SubtitleStyle"]))
lessons_text_1 = "• Protecting annotators from exposure to harmful content is essential."
story.append(Paragraph(lessons_text_1, styles["BodyStyle"]))
story.append(Spacer(1, 6))
lessons_text_2 = "• Cultural sensitivity and fairness are critical in moderation."
story.append(Paragraph(lessons_text_2, styles["BodyStyle"]))
story.append(Spacer(1, 6))
lessons_text_3 = "• Continuous iteration and feedback enhance model effectiveness and adoption."
story.append(Paragraph(lessons_text_3, styles["BodyStyle"]))

# Build PDF
doc.build(story)
