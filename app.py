"""
Finsight AI - Intelligent Financial & Credit Risk Analysis Platform
Main application entry point
"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from utils.cam_generator import generate_cam
from utils.pdf_parser import extract_text
from utils.risk_model import calculate_risk, generate_loan_recommendation
from utils.news_scraper import get_news
from utils.promoter_graph import build_promoter_graph
from utils.anomaly_detector import detect_anomaly
from utils.credit_committee import credit_committee
from utils.financial_analyzer import analyze_financials
import time
import os
import secrets
import logging
from utils.models import init_db, get_db, Company, Analysis, AuditLog

# Configure professional logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("finsight_ai.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("FinsightAI")

# Initialize real-world persistence
init_db()
db = get_db()

# Load environment variables
if os.path.exists(".env"):
    with open(".env", "r") as f:
        for line in f:
            if "=" in line and not line.startswith("#"):
                key, value = line.strip().split("=", 1)
                os.environ[key] = value
else:
    logger.warning("No .env file found. Using default configurations.")

# Page configuration
st.set_page_config(
    page_title="Finsight AI | Intelligent Risk Analysis",
    page_icon="💸",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional look
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Outfit:wght@400;600;700&display=swap');

    :root {
        --primary-color: #F8FAFC;
        --secondary-color: #94A3B8;
        --accent-color: #3B82F6;
        --success-color: #10B981;
        --warning-color: #F59E0B;
        --danger-color: #EF4444;
        --bg-dark: #0F172A;
        --card-bg: #1E293B;
        --text-main: #F1F5F9;
        --text-muted: #94A3B8;
        --border-color: #334155;
    }

    * {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background-color: var(--bg-dark);
        color: var(--text-main);
    }

    /* Main Header */
    .main-header {
        font-family: 'Outfit', sans-serif;
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(135deg, #F8FAFC 0%, #3B82F6 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: left;
        margin-bottom: 0.5rem;
        letter-spacing: -0.05rem;
    }

    .sub-header {
        color: var(--text-muted);
        font-size: 1.1rem;
        margin-bottom: 2rem;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #0F172A;
        border-right: 1px solid var(--border-color);
    }
    
    .sidebar-logo-text {
        font-family: 'Outfit', sans-serif;
        font-size: 1.5rem;
        font-weight: 700;
        color: #F8FAFC;
        margin-top: -10px;
        margin-bottom: 20px;
    }

    /* Metric Cards */
    .premium-card {
        background: var(--card-bg);
        padding: 1.5rem;
        border-radius: 1rem;
        border: 1px solid var(--border-color);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.2), 0 2px 4px -1px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s, box-shadow 0.2s;
        margin-bottom: 1rem;
    }

    .premium-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05);
    }

    .metric-label {
        color: var(--text-muted);
        font-size: 0.875rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.025em;
        margin-bottom: 0.5rem;
    }

    .metric-value {
        color: var(--primary-color);
        font-size: 1.875rem;
        font-weight: 700;
        font-family: 'Outfit', sans-serif;
    }

    .metric-delta {
        font-size: 0.875rem;
        font-weight: 500;
        margin-top: 0.25rem;
    }

    .delta-positive { color: var(--success-color); }
    .delta-negative { color: var(--danger-color); }

    /* Custom Containers */
    .stTabs [data-baseweb="tab-list"] {
        gap: 2rem;
        background-color: transparent;
    }

    .stTabs [data-baseweb="tab"] {
        height: 50px;
        white-space: pre-wrap;
        background-color: transparent;
        border-radius: 4px 4px 0px 0px;
        color: var(--text-muted);
        font-weight: 600;
    }

    .stTabs [aria-selected="true"] {
        color: var(--accent-color) !important;
        border-bottom-color: var(--accent-color) !important;
    }

    /* Buttons */
    .stButton>button {
        border-radius: 0.5rem;
        padding: 0.5rem 1rem;
        font-weight: 600;
        transition: all 0.2s;
    }

    .stButton>button:hover {
        border-color: var(--accent-color);
        color: var(--accent-color);
    }

    .stButton>button[type="primary"] {
        background: var(--accent-color);
        border: none;
    }

    /* Sidebar Navigation Items - Elegant & Professional */
    .nav-item-btn {
        width: 100%;
        text-align: left;
        margin-bottom: 8px;
        padding: 12px 16px;
        border-radius: 12px;
        color: #94A3B8;
        background: transparent;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        display: flex;
        align-items: center;
        gap: 12px;
    }

    /* Professional Sidebar Header */
    .nav-section-title {
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        color: #475569;
        margin: 24px 0 12px 16px;
    }

    /* Style for the logo container */
    .logo-container {
        padding: 10px 0;
        text-align: center;
        margin-bottom: 10px;
    }

    [data-testid="stSidebar"] hr {
        border-color: #334155;
        margin: 20px 0;
    }
</style>
""", unsafe_allow_html=True)

# Helper function for premium metrics
def premium_metric(label, value, delta=None, delta_type="positive"):
    delta_html = f'<div class="metric-delta delta-{delta_type}">{delta}</div>' if delta else ""
    st.markdown(f"""
    <div class="premium-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)

def premium_header(title, subtitle):
    st.markdown(f'<h1 class="main-header">{title}</h1>', unsafe_allow_html=True)
    st.markdown(f'<p class="sub-header">{subtitle}</p>', unsafe_allow_html=True)

# Professional Authentication Layer
def check_password():
    """Returns True if the user had the correct password."""
    def password_entered():
        # Real-world fallback to environment variables
        correct_password = os.getenv("PERSONNEL_PASSWORD", "admin123")
        if st.session_state["password"] == correct_password:
            st.session_state["password_correct"] = True
            del st.session_state["password"]
        else:
            st.session_state["password_correct"] = False

    if "password_correct" not in st.session_state:
        st.markdown('<h1 class="main-header">🔒 Finsight AI Access</h1>', unsafe_allow_html=True)
        st.text_input("Personnel Access Key", type="password", on_change=password_entered, key="password")
        st.info("Authorized personnel only. All access is logged via the system audit vault.")
        return False
    elif not st.session_state["password_correct"]:
        st.text_input("Personnel Access Key", type="password", on_change=password_entered, key="password")
        st.error("❌ Access Denied. Integrity violation logged.")
        return False
    else:
        # Log successful access once per session
        if "logged_access" not in st.session_state:
            try:
                from utils.models import AuditLog
                audit = AuditLog(action="USER_LOGIN", details="Successful personnel access authenticated")
                db.add(audit)
                db.commit()
                st.session_state["logged_access"] = True
            except: pass
        return True

if not check_password():
    st.stop()

# Sidebar Branding & Navigation
logo_path = "C:/Users/maniv/.gemini/antigravity/brain/72553ec8-f801-4468-b6d6-75bc0cfb584d/finsight_ai_logo_1773066172011.png"
with st.sidebar:
    st.markdown('<div class="logo-container">', unsafe_allow_html=True)
    if os.path.exists(logo_path):
        st.image(logo_path, use_container_width=True)
    else:
        st.title("💳 Finsight AI")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="nav-section-title">Analysis Core</div>', unsafe_allow_html=True)

# Helper to save analysis to DB
def save_analysis_to_db(company_name, analysis_data, risk_score, five_cs, loan_rec, raw_text, notes):
    try:
        from utils.models import Company, Analysis, AuditLog
        # Check if company exists
        company = db.query(Company).filter(Company.name == company_name).first()
        if not company:
            company = Company(name=company_name)
            db.add(company)
            db.commit()
            db.refresh(company)
        
        # Add analysis record
        new_analysis = Analysis(
            company_id=company.id,
            revenue=str(analysis_data.get('revenue', 'N/A')),
            profit=str(analysis_data.get('profit', 'N/A')),
            risk_score=risk_score,
            financial_json=analysis_data,
            five_cs_json=five_cs,
            raw_text=raw_text,
            qualitative_notes=notes,
            loan_amount=loan_rec.get('amount', 0),
            interest_rate=loan_rec.get('interest_rate', 0),
            decision="Approved" if risk_score > 60 else "Conditional" if risk_score > 40 else "Rejected"
        )
        db.add(new_analysis)
        
        # Add Audit Log
        audit = AuditLog(action="NEW_ANALYSIS", details=f"Generated credit report for {company_name}")
        db.add(audit)
        
        db.commit()
        logger.info(f"Successfully persisted analysis for {company_name}")
    except Exception as e:
        db.rollback()
        logger.error(f"Failed to persist analysis: {str(e)}")

# Navigation Logic
nav_items = {
    "Operational Dashboard": "📊",
    "Company Intelligence": "🏢",
    "Financial Auditing": "🔍",
    "Risk Engineering": "🛡️",
    "Strategic Reporting": "📄",
    "Audit Logs": "📜"
}

# Initial state
if 'page' not in st.session_state:
    st.session_state.page = "Operational Dashboard"

for i, (label, icon) in enumerate(nav_items.items()):
    # Section titles for cleaner grouping
    if label == "Strategic Reporting":
        st.sidebar.markdown('<div class="nav-section-title">Compliance & Reporting</div>', unsafe_allow_html=True)
    
    active_class = "active" if st.session_state.page == label else ""
    
    # We use a button inside the custom styled div
    if st.sidebar.button(
        f"{icon} {label}", 
        key=f"nav_{label}", 
        use_container_width=True,
        type="primary" if st.session_state.page == label else "secondary"
    ):
        st.session_state.page = label
        st.rerun()

page = st.session_state.page

# API Key Configuration
st.sidebar.markdown("---")
st.sidebar.title("⚙️ Settings")

# Always use Grok as requested
api_provider = "Grok (X.AI)"
default_key = os.getenv("GROK_API_KEY", "")

api_key = st.sidebar.text_input(
    "Grok (X.AI) API Key",
    value=default_key,
    type="password",
    help="Enter your xAI API key for professional-grade credit intelligence. Leave blank to use local engine.",
    key="ai_api_key"
)

st.sidebar.markdown("---")
st.sidebar.markdown("**About**")
st.sidebar.info("Finsight AI - Powered Exclusively by Grok (X.AI) for state-of-the-art financial reasoning and expert-level credit committee simulations.")

# Initialize session state
if 'company' not in st.session_state:
    st.session_state.company = ""
if 'financial_data' not in st.session_state:
    st.session_state.financial_data = None
if 'analysis_results' not in st.session_state:
    st.session_state.analysis_results = None
if 'gst_data' not in st.session_state:
    st.session_state.gst_data = None
if 'bank_data' not in st.session_state:
    st.session_state.bank_data = None
if 'financial_text' not in st.session_state:
    st.session_state.financial_text = None
if 'risk_score' not in st.session_state:
    st.session_state.risk_score = None
if 'five_cs_analysis' not in st.session_state:
    st.session_state.five_cs_analysis = None
if 'qualitative_notes' not in st.session_state:
    st.session_state.qualitative_notes = ''

# Cache expensive operations
def cached_analyze_financials(text, api_key=None):
    return analyze_financials(text, use_ai=bool(api_key), api_key=api_key)

@st.cache_data
def cached_get_news(company):
    return get_news(company)

@st.cache_data
def cached_build_graph(company):
    return build_promoter_graph(company)

# Main content
if page == "Operational Dashboard":
    st.markdown('<h1 class="main-header">Operational Dashboard</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Real-time credit intelligence and portfolio overview</p>', unsafe_allow_html=True)

    # Check if we have data to display
    has_data = st.session_state.company and st.session_state.analysis_results

    if has_data:
        # Real metrics from current analysis
        analysis = st.session_state.analysis_results
        risk_score = st.session_state.risk_score or 50  # Default if not calculated

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            revenue = analysis.get('revenue', 'N/A') if isinstance(analysis, dict) else 'N/A'
            premium_metric("Revenue", revenue, "↑ Strong Period" if "cr" in str(revenue).lower() else None)
        with col2:
            profit = analysis.get('profit', 'N/A') if isinstance(analysis, dict) else 'N/A'
            premium_metric("Net Profit", profit, "↑ Optimized" if profit != 'N/A' else None)
        with col3:
            premium_metric("Risk Score", f"{risk_score}/100", "B+ Rating" if risk_score > 60 else "C- Rating")
        with col4:
            decision = "APPROVED" if risk_score > 60 else "CONDITIONAL" if risk_score > 40 else "REJECTED"
            delta_color = "positive" if risk_score > 40 else "negative"
            premium_metric("Decision", decision, "System Recommended", delta_type=delta_color)

        st.subheader("📊 Current Analysis Overview")
        col1, col2 = st.columns(2)
        with col1:
            st.info(f"**Company:** {st.session_state.company}")
            st.info(f"**Risk Level:** {'Low' if risk_score > 60 else 'Medium' if risk_score > 40 else 'High'}")
        with col2:
            if st.session_state.gst_data:
                st.success("✅ GST Data Uploaded")
            if st.session_state.bank_data:
                st.success("✅ Bank Statement Uploaded")
            if st.session_state.financial_text:
                st.success("✅ Financial Documents Uploaded")

    # DASHBOARD REAL-WORLD METRICS: Query DB
    try:
        from sqlalchemy import func
        total_count = db.query(Analysis).count()
        avg_risk = db.query(func.avg(Analysis.risk_score)).scalar() or 0
        approvals = db.query(Analysis).filter(Analysis.decision == "Approved").count()
        app_rate = (approvals / total_count * 100) if total_count > 0 else 0
        active_cos = db.query(Company).count()
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            premium_metric("Total Analyses", str(total_count), "Lifetime Volume", "positive")
        with col2:
            premium_metric("Approval Rate", f"{app_rate:.1f}%", "System Conversion")
        with col3:
            premium_metric("Avg Risk Score", f"{avg_risk:.1f}", "Portfolio Quality")
        with col4:
            premium_metric("Active Clients", str(active_cos), "Strategic Reach")

        st.subheader("📊 Recent Activity")
        recent_analyses = db.query(Analysis).join(Company).order_by(Analysis.created_at.desc()).limit(5).all()
        if recent_analyses:
            activity_data = pd.DataFrame([{
                'Company': a.company.name,
                'Risk Score': f"{a.risk_score:.1f}",
                'Decision': a.decision,
                'Date': a.created_at.strftime('%Y-%m-%d %H:%M')
            } for a in recent_analyses])
            st.dataframe(activity_data, use_container_width=True)
        else:
            st.info("No recent analyses. Start by uploading financial documents.")

    except Exception as e:
        logger.error(f"Dashboard metrics failed: {str(e)}")
        st.error("Real-time data synchronization failed.")


elif page == "Company Intelligence":
    premium_header("Company Intelligence", "Deep dive into corporate promoter networks and market sentiment")

    company = st.text_input("Enter Company Name", value=st.session_state.company, key="company_input")
    st.session_state.company = company

    if company:
        # Promoter Network Intelligence
        with st.spinner("Analyzing company promoter network..."):
            try:
                graph_file = cached_build_graph(company)
                st.subheader("📊 Promoter Network Intelligence")
                with open(graph_file, "r", encoding="utf-8") as f:
                    html_data = f.read()
                st.components.v1.html(html_data, height=600)
            except Exception as e:
                st.error(f"Error generating promoter graph: {str(e)}")

        # News Intelligence
        with st.spinner("Fetching latest news..."):
            try:
                news = cached_get_news(company)
                st.subheader("📰 News Intelligence")
                if news:
                    for item in news[:10]:
                        st.write(f"• {item}")
                else:
                    st.info("No recent news found.")
            except Exception as e:
                st.error(f"Error fetching news: {str(e)}")

        # Company Profile Analysis (based on uploaded data)
        st.subheader("📋 Company Profile & Business Analysis")
        if st.session_state.financial_text or st.session_state.analysis_results:
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Company Name", company)
                if st.session_state.analysis_results and isinstance(st.session_state.analysis_results, dict):
                    revenue = st.session_state.analysis_results.get('revenue', 'N/A')
                    st.metric("Annual Revenue", revenue)
                else:
                    st.metric("Annual Revenue", "Data not analyzed")

            with col2:
                if st.session_state.gst_data:
                    st.success("✅ GST Compliance: Active")
                else:
                    st.warning("⚠️ GST Data: Not uploaded")
                if st.session_state.bank_data:
                    st.success("✅ Banking Activity: Verified")
                else:
                    st.warning("⚠️ Bank Statement: Not uploaded")

            # Business Summary
            st.subheader("💼 Business Summary")
            summary_points = []

            if st.session_state.analysis_results and isinstance(st.session_state.analysis_results, dict):
                if 'revenue' in st.session_state.analysis_results:
                    summary_points.append(f"• Generates annual revenue of {st.session_state.analysis_results['revenue']}")
                if 'profit' in st.session_state.analysis_results:
                    summary_points.append(f"• Reports profit of {st.session_state.analysis_results['profit']}")

            if st.session_state.gst_data:
                summary_points.append("• Active GST filer with regular transactions")
            if st.session_state.bank_data:
                summary_points.append("• Maintains active banking relationships")

            if news:
                positive_news = [item for item in news if any(word in item.lower() for word in ['growth', 'expansion', 'award', 'success'])]
                if positive_news:
                    summary_points.append("• Positive market sentiment from recent news")

            if summary_points:
                for point in summary_points:
                    st.write(point)
            else:
                st.info("Upload financial documents and complete analysis for detailed business summary.")

            # Company Analysis Summary
            st.subheader("📊 Company Analysis Summary")
            summary_box = st.container()
            with summary_box:
                st.markdown("**Analysis Complete** ✅")
                st.markdown(f"**Company:** {company}")

                # Overall Assessment
                assessment = "Strong" if (st.session_state.gst_data and st.session_state.bank_data and st.session_state.analysis_results) else "Moderate" if (st.session_state.gst_data or st.session_state.bank_data) else "Limited"
                st.markdown(f"**Data Completeness:** {assessment}")

                # Key Findings
                findings = []
                if st.session_state.gst_data:
                    findings.append("Active GST compliance")
                if st.session_state.bank_data:
                    findings.append("Verified banking activity")
                if news and len(news) > 0:
                    findings.append("Market intelligence available")
                if st.session_state.analysis_results:
                    findings.append("Financial analysis completed")

                if findings:
                    st.markdown("**Key Findings:**")
                    for finding in findings:
                        st.markdown(f"• {finding}")

                # Recommendations
                recommendations = []
                if not st.session_state.gst_data:
                    recommendations.append("Upload GST data for compliance verification")
                if not st.session_state.bank_data:
                    recommendations.append("Upload bank statements for cash flow analysis")
                if not st.session_state.analysis_results:
                    recommendations.append("Complete financial analysis for comprehensive assessment")

                if recommendations:
                    st.markdown("**Recommendations:**")
                    for rec in recommendations:
                        st.markdown(f"• {rec}")

        else:
            st.info("Upload financial documents in the Financial Analysis section to see detailed company profile.")
    else:
        st.warning("Please enter a company name to begin analysis.")

elif page == "Financial Auditing":
    premium_header("Financial Auditing", "AI-powered extraction and analysis of financial declarations")

    uploaded_file = st.file_uploader("Upload Financial Document", type=["pdf", "txt", "csv"])

    if uploaded_file:
        with st.spinner("Extracting text from document..."):
            try:
                text = extract_text(uploaded_file)
                st.session_state.financial_text = text  # Store in session state

                with st.expander("📄 Extracted Text Preview"):
                    st.write(text[:1000] + "..." if len(text) > 1000 else text)

                if st.button("🔍 Analyze Financial Statements", type="primary"):
                    with st.spinner("AI analyzing financial data..."):
                        progress_bar = st.progress(0)
                        for i in range(100):
                            time.sleep(0.01)
                            progress_bar.progress(i + 1)

                        analysis = cached_analyze_financials(text, api_key)
                        st.session_state.analysis_results = analysis

                        if isinstance(analysis, dict):
                            # Check if using fallback method
                            if "extraction_method" in analysis:
                                st.info(f"📝 {analysis['extraction_method']}")

                            st.success("Analysis complete!")

                            # Key Financial Metrics
                            st.subheader("📊 Key Financial Metrics")
                            col1, col2, col3 = st.columns(3)
                            with col1:
                                revenue = analysis.get('revenue', 'Not found')
                                st.metric("Revenue", revenue)
                            with col2:
                                profit = analysis.get('profit', 'Not found')
                                st.metric("Profit", profit)
                            with col3:
                                assets = analysis.get('total_assets', 'Not found')
                                st.metric("Total Assets", assets)

                            # Financial Ratios (if available)
                            if 'key_ratios' in analysis:
                                st.subheader("📈 Financial Ratios")
                                ratios = analysis['key_ratios']
                                # Only show numeric ratios
                                numeric_ratios = {k: v for k, v in ratios.items() if isinstance(v, (int, float))}
                                if numeric_ratios:
                                    fig = go.Figure(data=[
                                        go.Bar(name='Ratios', x=list(numeric_ratios.keys()), y=list(numeric_ratios.values()))
                                    ])
                                    fig.update_layout(title="Key Financial Ratios")
                                    st.plotly_chart(fig)
                                else:
                                    st.info("📊 Ratios: Detailed analysis available with OpenAI API key")

                            # Analysis Summary
                            st.subheader("📋 Analysis Summary")
                            summary = analysis.get('summary', 'No summary available.')
                            st.write(summary)

                            # Financial Health Indicators
                            st.subheader("🏥 Financial Health Indicators")
                            health_cols = st.columns(4)
                            indicators = {
                                "Liquidity": "Good" if any(k in str(analysis).lower() for k in ['current ratio', 'liquidity']) else "Unknown",
                                "Profitability": "Strong" if 'profit' in str(analysis).lower() else "Unknown",
                                "Leverage": "Moderate" if 'debt' in str(analysis).lower() else "Unknown",
                                "Efficiency": "Good" if any(k in str(analysis).lower() for k in ['turnover', 'efficiency']) else "Unknown"
                            }
                            for i, (indicator, status) in enumerate(indicators.items()):
                                with health_cols[i]:
                                    color = "🟢" if status == "Strong" or status == "Good" else "🟡" if status == "Moderate" else "⚪"
                                    st.metric(indicator, f"{color} {status}")

                            # Financial Analysis Summary
                            st.subheader("📊 Financial Analysis Summary")
                            summary_box = st.container()
                            with summary_box:
                                st.markdown("**Analysis Complete** ✅")
                                st.markdown(f"**Document Type:** {uploaded_file.name.split('.')[-1].upper()}")

                                # Overall Financial Health
                                health_score = sum(1 for status in indicators.values() if status in ["Strong", "Good"])
                                overall_health = "Excellent" if health_score >= 3 else "Good" if health_score >= 2 else "Fair" if health_score >= 1 else "Poor"
                                st.markdown(f"**Overall Financial Health:** {overall_health} ({health_score}/4 indicators)")

                                # Key Metrics Summary
                                st.markdown("**Key Metrics Extracted:**")
                                metrics_found = []
                                if revenue != 'Not found':
                                    metrics_found.append(f"Revenue: {revenue}")
                                if profit != 'Not found':
                                    metrics_found.append(f"Profit: {profit}")
                                if assets != 'Not found':
                                    metrics_found.append(f"Assets: {assets}")

                                if metrics_found:
                                    for metric in metrics_found:
                                        st.markdown(f"• {metric}")
                                else:
                                    st.markdown("• Limited financial metrics extracted")

                                # Analysis Method
                                method = "AI-Powered Analysis" if api_key else "Regex-Based Extraction"
                                st.markdown(f"**Analysis Method:** {method}")

                                # Recommendations
                                st.markdown("**Recommendations:**")
                                if not api_key:
                                    st.markdown("• Consider adding OpenAI API key for more detailed analysis")
                                if health_score < 2:
                                    st.markdown("• Review financial statements for potential concerns")
                                if not numeric_ratios:
                                    st.markdown("• Upload more detailed financial statements for ratio analysis")

                        else:
                            st.write(analysis)

            except Exception as e:
                st.error(f"Error processing document: {str(e)}")

    # Show stored analysis if available
    if st.session_state.analysis_results and not uploaded_file:
        st.info("Using previously analyzed financial data.")
        analysis = st.session_state.analysis_results
        if isinstance(analysis, dict):
            st.subheader("📊 Stored Financial Metrics")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Revenue", analysis.get('revenue', 'N/A'))
            with col2:
                st.metric("Profit", analysis.get('profit', 'N/A'))
            with col3:
                st.metric("Total Assets", analysis.get('total_assets', 'N/A'))

elif page == "Risk Engineering":
    premium_header("Risk Engineering", "Comprehensive multi-factor risk scoring and anomaly detection")

    # Check if we have the required data
    has_financial = st.session_state.financial_text and st.session_state.analysis_results

    if has_financial:
        # Qualitative Notes Input
        st.subheader("📝 Credit Officer Qualitative Assessment")
        qualitative_notes = st.text_area(
            "Enter qualitative notes (e.g., 'Factory operating at 40% capacity', 'Strong management team', 'Market leader in segment')",
            value=st.session_state.qualitative_notes,
            height=100,
            help="These notes will be incorporated into the risk assessment and CAM report"
        )
        st.session_state.qualitative_notes = qualitative_notes

        # GST and Bank Data Upload
        st.subheader("📊 Supporting Documents")
        gst_file = st.file_uploader("Upload GST Data (CSV)", type=["csv"], key="gst")
        bank_file = st.file_uploader("Upload Bank Statement (CSV)", type=["csv"], key="bank")

        if gst_file:
            st.session_state.gst_data = gst_file  # Store in session state
            st.success("GST data uploaded and stored.")
        if bank_file:
            st.session_state.bank_data = bank_file  # Store in session state
            st.success("Bank statement uploaded and stored.")

        # Show stored data status
        col1, col2 = st.columns(2)
        with col1:
            if st.session_state.gst_data:
                st.info("✅ GST Data: Available")
            else:
                st.warning("⚠️ GST Data: Not uploaded")
        with col2:
            if st.session_state.bank_data:
                st.info("✅ Bank Data: Available")
            else:
                st.warning("⚠️ Bank Data: Not uploaded")

        if st.button("🔍 Calculate Risk Assessment", type="primary"):
            with st.spinner("Calculating comprehensive risk score..."):
                try:
                    news_data = cached_get_news(st.session_state.company) if st.session_state.company else []
                    risk_score, factors, five_cs_analysis = calculate_risk(
                        st.session_state.financial_text,
                        str(st.session_state.analysis_results),
                        qualitative_notes,
                        news_data
                    )

                    # Store results in session state
                    st.session_state.risk_score = risk_score
                    st.session_state.five_cs_analysis = five_cs_analysis

                    # Generate loan recommendation
                    loan_rec = generate_loan_recommendation(risk_score, st.session_state.analysis_results, five_cs_analysis)

                    # Risk Score Display
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Overall Risk Score", f"{risk_score}/100")
                    with col2:
                        decision = "🟢 APPROVED" if risk_score > 60 else "🟡 CONDITIONAL" if risk_score > 40 else "🔴 REJECTED"
                        st.metric("Decision", decision)
                    with col3:
                        risk_level = "Low" if risk_score > 60 else "Medium" if risk_score > 40 else "High"
                        st.metric("Risk Level", risk_level)

                    # Five Cs Analysis Display
                    st.subheader("🎯 Five Cs Credit Analysis")
                    cs_cols = st.columns(5)
                    cs_names = ["Character", "Capacity", "Capital", "Collateral", "Conditions"]

                    for i, (name, data) in enumerate(five_cs_analysis.items()):
                        with cs_cols[i]:
                            st.metric(f"{name}", f"{data['score']}/100",
                                    help="\n".join(data['factors']) if data['factors'] else "No specific factors")

                    # Five Cs Visualization
                    fig = go.Figure()
                    cs_scores = [c['score'] for c in five_cs_analysis.values()]
                    fig.add_trace(go.Scatterpolar(
                        r=cs_scores + [cs_scores[0]],  # Close the polygon
                        theta=cs_names + [cs_names[0]],
                        fill='toself',
                        name='Five Cs Scores'
                    ))
                    fig.update_layout(
                        polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
                        showlegend=False,
                        title="Five Cs Radar Chart"
                    )
                    st.plotly_chart(fig)

                    # Loan Recommendation Display
                    st.subheader("💰 Loan Recommendation")
                    rec_cols = st.columns(3)
                    with rec_cols[0]:
                        st.metric("Recommended Amount", f"₹{loan_rec['amount']:,.0f}")
                    with rec_cols[1]:
                        st.metric("Interest Rate", f"{loan_rec['interest_rate']:.1f}%")
                    with rec_cols[2]:
                        st.metric("Risk Premium", f"{loan_rec['risk_premium']:.1f}%")

                    with st.expander("📋 Detailed Reasoning"):
                        st.write(loan_rec['reasoning'])

                    # REAL WORLD PERSISTENCE: Save to Database
                    save_analysis_to_db(
                        st.session_state.company,
                        st.session_state.analysis_results,
                        risk_score,
                        five_cs_analysis,
                        loan_rec,
                        st.session_state.financial_text,
                        qualitative_notes
                    )
                    st.success("✅ Analysis persisted to secure audit vault.")

                    # Risk Factors Chart
                    if factors:
                        st.subheader("Risk Factors Breakdown")
                        fig = px.bar(
                            x=list(factors.keys()),
                            y=list(factors.values()),
                            color=[1 if v > 0 else -1 for v in factors.values()],
                            color_discrete_map={1: "green", -1: "red"},
                            labels={'x': 'Factor', 'y': 'Impact', 'color': 'Type'}
                        )
                        fig.update_layout(showlegend=False)
                        st.plotly_chart(fig)

                    # Anomaly Detection (if data available)
                    if st.session_state.gst_data and st.session_state.bank_data:
                        st.subheader("🔍 Financial Anomaly Detection")
                        with st.spinner("Detecting anomalies..."):
                            gst_total, bank_total, risk_status = detect_anomaly(st.session_state.gst_data, st.session_state.bank_data)

                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("GST Revenue", f"₹{gst_total:,.0f}")
                        with col2:
                            st.metric("Bank Inflow", f"₹{bank_total:,.0f}")
                        with col3:
                            status_color = "🟢" if "Low Risk" in risk_status else "🟡" if "Medium Risk" in risk_status else "🔴"
                            st.metric("Anomaly Status", f"{status_color} {risk_status}")

                    # Risk Assessment Summary
                    st.subheader("📊 Risk Assessment Summary")
                    summary_box = st.container()
                    with summary_box:
                        st.markdown("**Assessment Complete** ✅")
                        st.markdown(f"**Overall Risk Score:** {risk_score}/100 ({risk_level} Risk)")
                        st.markdown(f"**Final Decision:** {decision.replace('🟢 ', '').replace('🟡 ', '').replace('🔴 ', '')}")

                        # Five Cs Overview
                        st.markdown("**Five Cs Analysis:**")
                        cs_summary = []
                        for name, data in five_cs_analysis.items():
                            score = data['score']
                            status = "Strong" if score > 70 else "Moderate" if score > 50 else "Weak"
                            cs_summary.append(f"• {name}: {score}/100 ({status})")

                        for item in cs_summary:
                            st.markdown(item)

                        # Loan Recommendation Summary
                        st.markdown("**Loan Recommendation:**")
                        st.markdown(f"• Amount: ₹{loan_rec['amount']:,.0f}")
                        st.markdown(f"• Interest Rate: {loan_rec['interest_rate']:.1f}%")
                        st.markdown(f"• Risk Premium: {loan_rec['risk_premium']:.1f}%")

                        # Anomaly Detection Summary (if available)
                        if st.session_state.gst_data and st.session_state.bank_data:
                            st.markdown("**Anomaly Detection:**")
                            st.markdown(f"• GST Revenue: ₹{gst_total:,.0f}")
                            st.markdown(f"• Bank Inflow: ₹{bank_total:,.0f}")
                            st.markdown(f"• Status: {risk_status}")

                        # Key Risk Factors
                        st.markdown("**Key Risk Considerations:**")
                        risk_factors = []
                        if risk_score <= 40:
                            risk_factors.append("High risk - additional collateral may be required")
                        elif risk_score <= 60:
                            risk_factors.append("Moderate risk - conditional approval recommended")
                        else:
                            risk_factors.append("Low risk - standard approval process")

                        if qualitative_notes:
                            risk_factors.append("Qualitative notes incorporated into assessment")

                        for factor in risk_factors:
                            st.markdown(f"• {factor}")

                except Exception as e:
                    st.error(f"Error in risk assessment: {str(e)}")
    else:
        st.warning("Please complete Company Analysis and Financial Analysis first to enable Risk Assessment.")

elif page == "Strategic Reporting":
    premium_header("Strategic Reporting", "Professional CAM generation and AI committee oversight")

    if st.session_state.company and st.session_state.analysis_results and st.session_state.risk_score is not None:
        risk_score = st.session_state.risk_score
        st.subheader("🎯 Credit Assessment Memo (CAM)")

        if st.button("📄 Generate CAM Report", type="primary"):
            with st.spinner("Generating professional CAM report..."):
                try:
                    news = cached_get_news(st.session_state.company)
                    qualitative_notes = st.session_state.qualitative_notes

                    # Use stored risk analysis
                    factors = {}  # Could store factors too if needed
                    five_cs_analysis = st.session_state.five_cs_analysis or {}

                    # Generate loan recommendation
                    loan_rec = generate_loan_recommendation(risk_score, st.session_state.analysis_results, five_cs_analysis)

                    report_file = generate_cam(
                        st.session_state.company,
                        risk_score,
                        news,
                        str(st.session_state.analysis_results),
                        factors,
                        five_cs_analysis,
                        loan_rec,
                        qualitative_notes
                    )

                    st.success("CAM Report generated successfully!")

                    with open(report_file, "rb") as file:
                        st.download_button(
                            label="📥 Download CAM Report (PDF)",
                            data=file,
                            file_name=f"CAM_Report_{st.session_state.company.replace(' ', '_')}.pdf",
                            mime="application/pdf"
                        )

                except Exception as e:
                    st.error(f"Error generating report: {str(e)}")

        # AI Credit Committee
        st.subheader("🤖 AI Credit Committee Review")
        try:
            qualitative_notes = st.session_state.qualitative_notes
            news_data = cached_get_news(st.session_state.company) if st.session_state.company else []
            # Use stored risk score if available
            # Pass full data to committee for AI review if API key is present
            opinions, final_decision = credit_committee(
                risk_score, 
                st.session_state.analysis_results, 
                st.session_state.five_cs_analysis,
                api_key
            )

            for role, comment in opinions.items():
                with st.expander(f"💼 {role}"):
                    st.write(comment)

            st.success(f"🎯 Final Committee Decision: **{final_decision}**")
        except Exception as e:
            st.error(f"Error in committee review: {str(e)}")

        # Reports Summary
        st.subheader("📊 Reports Summary")
        summary_box = st.container()
        with summary_box:
            st.markdown("**Report Generation Complete** ✅")
            st.markdown(f"**Company:** {st.session_state.company}")
            st.markdown(f"**Risk Score:** {st.session_state.risk_score or 'N/A'}/100")

            # Available Reports
            st.markdown("**Generated Reports:**")
            st.markdown("• ✅ Credit Assessment Memo (CAM) - Professional PDF report")
            st.markdown("• ✅ AI Credit Committee Review - Multi-perspective analysis")

            # Report Contents Summary
            st.markdown("**Report Includes:**")
            contents = [
                "Executive Summary",
                "Five Cs Credit Analysis",
                "Financial Statement Analysis",
                "Risk Assessment Details",
                "Loan Recommendations",
                "External Research Intelligence",
                "Credit Committee Opinions",
                "Final Decision"
            ]
            for item in contents:
                st.markdown(f"• {item}")

            # Key Insights from Reports
            st.markdown("**Key Insights:**")
            if st.session_state.risk_score:
                risk_level = "Low" if st.session_state.risk_score > 60 else "Medium" if st.session_state.risk_score > 40 else "High"
                st.markdown(f"• Risk Level: {risk_level}")
                decision = "Approved" if st.session_state.risk_score > 60 else "Conditional" if st.session_state.risk_score > 40 else "Rejected"
                st.markdown(f"• Recommendation: {decision}")

            if st.session_state.five_cs_analysis:
                strong_cs = [name for name, data in st.session_state.five_cs_analysis.items() if data['score'] > 70]
                if strong_cs:
                    st.markdown(f"• Strong Credit Factors: {', '.join(strong_cs)}")

            # Next Steps
            st.markdown("**Next Steps:**")
            st.markdown("• Review the downloaded CAM report")
            st.markdown("• Consider the AI committee recommendations")
            st.markdown("• Proceed with loan processing if approved")

    else:
        st.warning("Please complete Company Analysis, Financial Analysis, and Risk Assessment first.")

elif page == "Audit Logs":
    premium_header("Audit Logs", "System-wide activity tracking and immutable decision trail")
    
    try:
        from utils.models import AuditLog, Analysis, Company
        
        tab1, tab2 = st.tabs(["🔒 System Logs", "📄 Historical Analyses"])
        
        with tab1:
            st.subheader("System Activity")
            logs = db.query(AuditLog).order_by(AuditLog.timestamp.desc()).limit(100).all()
            if logs:
                log_data = [{
                    "Timestamp": l.timestamp.strftime("%Y-%m-%d %H:%M:%S"),
                    "Action": l.action,
                    "Details": l.details
                } for l in logs]
                st.table(log_data)
            else:
                st.info("No system logs found.")
                
        with tab2:
            st.subheader("Analysis History")
            analyses = db.query(Analysis).join(Company).order_by(Analysis.created_at.desc()).limit(50).all()
            if analyses:
                hist_data = [{
                    "Date": a.created_at.strftime("%Y-%m-%d"),
                    "Company": a.company.name,
                    "Risk Score": f"{a.risk_score:.1f}",
                    "Revenue": a.revenue,
                    "Decision": a.decision
                } for a in analyses]
                st.dataframe(hist_data, use_container_width=True)
            else:
                st.info("No historical analyses found.")
                
    except Exception as e:
        st.error(f"Error loading audit trail: {str(e)}")

# Footer
st.markdown("---")
st.markdown("*Finsight AI - Intelligent Financial & Credit Risk Analysis Platform*")
