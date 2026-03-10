from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import os

def create_presentation():
    prs = Presentation()
    
    # helper to add a slide with title and content
    def add_slide(title_text, content_points=None, image_path=None):
        slide_layout = prs.slide_layouts[1] # Title and Content
        slide = prs.slides.add_slide(slide_layout)
        title = slide.shapes.title
        title.text = title_text
        
        if content_points:
            tf = slide.placeholders[1].text_frame
            for point in content_points:
                p = tf.add_paragraph()
                p.text = point
                p.level = 0
                
        if image_path and os.path.exists(image_path):
            # Adjust image to fit on the right or bottom
            left = Inches(6)
            top = Inches(2)
            width = Inches(3.5)
            slide.shapes.add_picture(image_path, left, top, width=width)

    # 1. Title Slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Finsight AI"
    subtitle.text = "Intelligent Financial & Credit Risk Analysis Platform\nNational Hackathon - Prototype Presentation"
    
    # 2. Basic Details Slide
    add_slide("Project Overview", [
        "FinTech Domain: Intelligent Credit Assessment",
        "Target: Financial Institutions and Credit Analysts",
        "Key Innovation: Hybrid IntelliParser™ Engine (GPT-4o + Local Heuristics)",
        "Goal: Reduce Loan TAT from 48 hours to 45 seconds"
    ])

    # 3. Problem Statement
    add_slide("The Problem Statement", [
        "Siloed Data: Documents, GST, and News are not integrated",
        "Manual Bias: Human error in risk scoring",
        "Inefficiency: Long turnaround times (TAT)",
        "Fraud Detection Gap: Difficult to spot anomalies between GST and Bank data"
    ])

    # 4. Technical Architecture
    # Using the generated architecture mockup
    arch_img = r"C:\Users\maniv\.gemini\antigravity\brain\0b34a7ef-a7c3-4f25-98b1-2b99fd0b5208\intellicredit_architecture_mockup_1772905966505.png"
    add_slide("Technical Architecture", [
        "UI Layer: Streamlit High-Performance Web Dashboard",
        "Intelligence Layer: Python pipelines + OpenAI GPT-4o",
        "Analysis Core: Proprietary Risk Modeling (5Cs Framework)",
        "Data Engine: IntelliParser™ (Hybrid Extraction)"
    ], image_path=arch_img)

    # 5. Key Prototype Features
    dashboard_img = r"C:\Users\maniv\.gemini\antigravity\brain\0b34a7ef-a7c3-4f25-98b1-2b99fd0b5208\intellicredit_after_rerun_1772904130063.png"
    add_slide("Prototype Functionality", [
        "Operational Dashboard: Real-time portfolio metrics",
        "Company Intelligence: NetworkX-powered promoter visualizer",
        "Anomaly Detection: Automated matching of Bank inflows vs GST revenues",
        "AI Committee: Simulated expert oversight for unbiased decisions"
    ], image_path=dashboard_img)

    # 6. Tools & Methods
    add_slide("Tools & Implementation Methods", [
        "Languages: Python 3.11",
        "AI/ML: OpenAI API (GPT-4o), NLTK, Regex (IntelliParser)",
        "Frontend: Streamlit, Plotly, NetworkX",
        "Reporting: Automated CAM Generation (PDF Orchestration)",
        "Methods: Deterministic Heuristic Extraction + Generative AI Reasoning"
    ])

    # 7. Real-world Application & Scalability
    add_slide("Scalability & Future Relevance", [
        "API-First Architecture: Seamless CBS integration",
        "Scalability: Lightweight local engine allows for edge-processing secure data",
        "SME Credit Gap: Direct solution for rapid small business lending",
        "Risk Mitigation: Hard-coded logic to detect creative accounting (GST/Bank anomalies)"
    ])

    # 8. Conclusion
    add_slide("Conclusion", [
        "Finsight AI is ready for live-pilot deployment",
        "Significant reduction in operational costs",
        "Standardized credit scoring for financial inclusion",
        "Thank You - Q&A"
    ])

    # Save
    output_path = r"d:\FinsightAI\Finsight_AI_Hackathon_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved to {output_path}")

if __name__ == "__main__":
    create_presentation()
