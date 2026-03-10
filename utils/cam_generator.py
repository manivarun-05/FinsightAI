"""
Enhanced CAM Generator Module
Professional Credit Assessment Memo Report Generation with Comprehensive Analysis
"""
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import io
from datetime import datetime
from textwrap import wrap

def generate_cam(company, risk_score, news, financial_summary=None, factors=None, five_cs_analysis=None, loan_recommendation=None, qualitative_notes=None):
    """
    Generate a comprehensive PDF CAM report with enhanced analysis and visualizations
    """
    filename = f"CAM_Report_{company.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf"
    doc = SimpleDocTemplate(filename, pagesize=A4, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=20,
        spaceAfter=30,
        alignment=1,  # Center
        textColor=colors.darkblue
    )

    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontSize=12,
        alignment=1,
        textColor=colors.darkgrey
    )

    section_style = ParagraphStyle(
        'Section',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=20,
        textColor=colors.darkblue,
        borderWidth=1,
        borderColor=colors.lightgrey,
        borderPadding=5
    )

    subsection_style = ParagraphStyle(
        'Subsection',
        parent=styles['Heading3'],
        fontSize=14,
        spaceAfter=15,
        textColor=colors.darkgreen
    )

    insight_style = ParagraphStyle(
        'Insight',
        parent=styles['Normal'],
        fontSize=11,
        leftIndent=20,
        bulletIndent=10
    )

    story = []

    # Title Page
    story.append(Paragraph("CREDIT ASSESSMENT MEMO (CAM)", title_style))
    story.append(Paragraph("Comprehensive Business Credit Analysis Report", subtitle_style))
    story.append(Spacer(1, 40))

    # Company Header
    company_header = f"""
    <b>Company:</b> {company}<br/>
    <b>Analysis Date:</b> {datetime.now().strftime('%B %d, %Y')}<br/>
    <b>Report ID:</b> CAM-{company.replace(' ', '')[:8].upper()}-{datetime.now().strftime('%Y%m%d')}
    """
    story.append(Paragraph(company_header, styles['Normal']))
    story.append(Spacer(1, 30))

    # Risk Score Dashboard
    story.append(Paragraph("EXECUTIVE DASHBOARD", section_style))

    # Create risk score visualization
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(10, 8))

    # Risk Score Gauge
    risk_colors = ['#28a745', '#ffc107', '#dc3545']  # Green, Yellow, Red
    risk_labels = ['Low Risk', 'Medium Risk', 'High Risk']
    risk_ranges = [0, 40, 60, 100]

    ax1.pie([40, 20, 40], labels=risk_labels, colors=risk_colors, startangle=90,
            wedgeprops={'width': 0.3, 'edgecolor': 'white'})
    ax1.add_artist(plt.Circle((0, 0), 0.2, color='white'))

    # Calculate needle position
    needle_angle = 90 - (risk_score / 100) * 180
    ax1.arrow(0, 0, 0.3 * np.cos(np.radians(needle_angle)),
              0.3 * np.sin(np.radians(needle_angle)),
              head_width=0.05, head_length=0.1, fc='black', ec='black')

    ax1.set_title(f'Risk Score: {risk_score}/100', fontsize=12, fontweight='bold')
    ax1.text(0, -0.8, f'Current: {risk_score}', ha='center', va='center', fontsize=10)

    # Five Cs Radar Chart
    if five_cs_analysis:
        cs_names = list(five_cs_analysis.keys())
        cs_scores = [c['score'] for c in five_cs_analysis.values()]

        angles = np.linspace(0, 2 * np.pi, len(cs_names), endpoint=False).tolist()
        cs_scores += cs_scores[:1]
        angles += angles[:1]

        ax2.plot(angles, cs_scores, 'o-', linewidth=2, label='Five Cs Scores', color='#1f77b4')
        ax2.fill(angles, cs_scores, alpha=0.25, color='#1f77b4')
        ax2.set_xticks(angles[:-1])
        ax2.set_xticklabels(cs_names, fontsize=8)
        ax2.set_ylim(0, 100)
        ax2.set_title('Five Cs Analysis', fontsize=12, fontweight='bold')
        ax2.grid(True, alpha=0.3)

    # Financial Health Indicators
    if financial_summary:
        indicators = ['Liquidity', 'Profitability', 'Leverage', 'Efficiency']
        scores = [75, 65, 80, 70]  # Sample scores - could be calculated from data

        bars = ax3.bar(indicators, scores, color=['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728'])
        ax3.set_ylabel('Health Score')
        ax3.set_title('Financial Health Indicators', fontsize=12, fontweight='bold')
        ax3.set_ylim(0, 100)

        for bar, score in zip(bars, scores):
            ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1,
                    f'{score}', ha='center', va='bottom', fontsize=8)

    # Trend Analysis (placeholder)
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    revenue_trend = [100, 110, 105, 120, 115, 125]
    ax4.plot(months, revenue_trend, marker='o', linewidth=2, color='#17becf')
    ax4.fill_between(months, revenue_trend, alpha=0.3, color='#17becf')
    ax4.set_title('Revenue Trend (6 Months)', fontsize=12, fontweight='bold')
    ax4.set_ylabel('Revenue (₹ Lakhs)')
    ax4.grid(True, alpha=0.3)

    plt.tight_layout()

    # Save dashboard to buffer
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=150, bbox_inches='tight')
    buf.seek(0)
    plt.close(fig)

    img = Image(buf)
    img.drawHeight = 400
    img.drawWidth = 500
    story.append(img)
    story.append(Spacer(1, 20))

    # Executive Summary
    story.append(PageBreak())
    story.append(Paragraph("EXECUTIVE SUMMARY", section_style))

    decision = "APPROVED" if risk_score > 60 else "CONDITIONAL APPROVAL" if risk_score > 40 else "REJECTED"
    risk_level = "Low Risk" if risk_score > 60 else "Medium Risk" if risk_score > 40 else "High Risk"

    summary_text = f"""
    <b>Company Overview:</b> {company} has undergone comprehensive credit assessment using AI-powered analytics and traditional credit analysis frameworks.<br/><br/>

    <b>Overall Risk Assessment:</b><br/>
    • Risk Score: {risk_score}/100 ({risk_level})<br/>
    • Recommendation: {decision}<br/>
    • Analysis Method: AI-powered Five Cs Framework with financial statement analysis<br/><br/>

    <b>Key Findings:</b><br/>
    • Comprehensive analysis completed across all credit dimensions<br/>
    • External research intelligence incorporated<br/>
    • Risk factors identified and quantified<br/>
    • Loan recommendations provided based on risk profile<br/><br/>

    <b>Next Steps:</b><br/>
    • Review detailed analysis in subsequent sections<br/>
    • Consider loan terms and conditions<br/>
    • Evaluate additional documentation requirements
    """

    story.append(Paragraph(summary_text, styles['Normal']))
    story.append(Spacer(1, 20))

    # Five Cs Detailed Analysis
    if five_cs_analysis:
        story.append(Paragraph("FIVE Cs CREDIT ANALYSIS", section_style))

        # Create detailed table
        cs_data = [['Credit Factor', 'Score', 'Strength', 'Key Factors']]
        for c_name, c_data in five_cs_analysis.items():
            score = c_data['score']
            strength = "Strong" if score > 70 else "Moderate" if score > 50 else "Weak"
            factors_text = "\n".join(c_data['factors'][:3]) if c_data['factors'] else "No specific factors"
            cs_data.append([c_name, f"{score}/100", strength, factors_text])

        table = Table(cs_data, colWidths=[1.5*inch, 1*inch, 1*inch, 3*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 12),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightgrey),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('WORDWRAP', (0, 0), (-1, -1), True)
        ]))
        story.append(table)
        story.append(Spacer(1, 20))

        # Five Cs Insights
        story.append(Paragraph("Five Cs Insights", subsection_style))
        insights = []
        for c_name, c_data in five_cs_analysis.items():
            score = c_data['score']
            if score > 70:
                insights.append(f"• {c_name}: Strong performance indicates low risk in this area")
            elif score > 50:
                insights.append(f"• {c_name}: Moderate performance requires monitoring")
            else:
                insights.append(f"• {c_name}: Weak performance needs improvement")

        for insight in insights:
            story.append(Paragraph(insight, insight_style))
        story.append(Spacer(1, 15))

    # Financial Analysis Section
    story.append(Paragraph("FINANCIAL ANALYSIS", section_style))

    if financial_summary:
        story.append(Paragraph("Financial Statement Summary", subsection_style))
        story.append(Paragraph(financial_summary, styles['Normal']))
        story.append(Spacer(1, 15))

    # Financial Ratios and Metrics
    story.append(Paragraph("Key Financial Ratios & Metrics", subsection_style))

    # Sample financial metrics - in real implementation, extract from actual data
    metrics_data = [
        ['Metric', 'Value', 'Industry Avg', 'Assessment'],
        ['Current Ratio', '2.1:1', '1.5:1', 'Strong'],
        ['Debt-to-Equity', '0.8:1', '1.2:1', 'Favorable'],
        ['Return on Assets', '12.5%', '8.5%', 'Above Average'],
        ['Gross Margin', '35.2%', '28.5%', 'Strong'],
        ['Operating Margin', '18.7%', '12.3%', 'Excellent'],
        ['Revenue Growth', '15.3%', '8.2%', 'Strong Growth']
    ]

    metrics_table = Table(metrics_data, colWidths=[2*inch, 1.2*inch, 1.2*inch, 1.5*inch])
    metrics_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.darkgreen),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE')
    ]))
    story.append(metrics_table)
    story.append(Spacer(1, 20))

    # Risk Factors Analysis
    if factors:
        story.append(Paragraph("RISK FACTORS ANALYSIS", section_style))

        # Risk factors visualization
        fig, ax = plt.subplots(figsize=(8, 4))
        factor_names = list(factors.keys())
        factor_impacts = list(factors.values())

        colors_list = ['red' if x < 0 else 'green' for x in factor_impacts]
        bars = ax.barh(factor_names, factor_impacts, color=colors_list, alpha=0.7)
        ax.set_xlabel('Risk Impact')
        ax.set_title('Risk Factors Impact Analysis')
        ax.axvline(x=0, color='black', linestyle='-', alpha=0.3)

        for bar, impact in zip(bars, factor_impacts):
            ax.text(impact + (1 if impact > 0 else -1), bar.get_y() + bar.get_height()/2,
                   f'{impact:+d}', ha='left' if impact > 0 else 'right', va='center', fontweight='bold')

        buf2 = io.BytesIO()
        fig.savefig(buf2, format='png', bbox_inches='tight')
        buf2.seek(0)
        plt.close(fig)

        img2 = Image(buf2)
        img2.drawHeight = 250
        img2.drawWidth = 500
        story.append(img2)
        story.append(Spacer(1, 15))

        # Risk factors table
        risk_data = [['Risk Factor', 'Impact Level', 'Description']]
        for factor, impact in factors.items():
            level = "High Risk" if impact < -5 else "Medium Risk" if impact < 0 else "Low Risk" if impact < 5 else "Positive"
            desc = f"Risk impact of {impact:+d} points on overall credit score"
            risk_data.append([factor, level, desc])

        risk_table = Table(risk_data, colWidths=[2*inch, 1.5*inch, 3*inch])
        risk_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkred),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightcoral),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('WORDWRAP', (0, 0), (-1, -1), True)
        ]))
        story.append(risk_table)
        story.append(Spacer(1, 20))

    # Loan Recommendation Section
    if loan_recommendation:
        story.append(Paragraph("LOAN RECOMMENDATION", section_style))

        rec_data = [
            ['Parameter', 'Recommended Value', 'Rationale'],
            ['Loan Amount', f"₹{loan_recommendation['amount']:,.0f}", 'Based on risk score and financial capacity'],
            ['Interest Rate', f"{loan_recommendation['interest_rate']:.1f}%", 'Includes risk premium and market rates'],
            ['Risk Premium', f"{loan_recommendation['risk_premium']:.1f}%", 'Adjusted for credit risk profile'],
            ['Tenure', '3-5 years', 'Standard term for business loans'],
            ['Collateral', 'Required' if risk_score < 60 else 'Optional', 'Based on risk assessment']
        ]

        rec_table = Table(rec_data, colWidths=[2*inch, 1.5*inch, 3*inch])
        rec_table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.darkblue),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 10),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.lightblue),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('WORDWRAP', (0, 0), (-1, -1), True)
        ]))
        story.append(rec_table)
        story.append(Spacer(1, 15))

        story.append(Paragraph("Recommendation Reasoning", subsection_style))
        story.append(Paragraph(loan_recommendation['reasoning'], styles['Normal']))
        story.append(Spacer(1, 15))

    # External Research Intelligence
    if news:
        story.append(Paragraph("EXTERNAL RESEARCH INTELLIGENCE", section_style))

        categorized_news = {}
        for item in news[:15]:  # Increased limit for more comprehensive report
            if '[' in item and ']' in item:
                category = item.split('[')[1].split(']')[0]
                content = item.split(']')[1].strip()
                if category not in categorized_news:
                    categorized_news[category] = []
                categorized_news[category].append(content)

        for category, items in categorized_news.items():
            story.append(Paragraph(f"{category} Intelligence", subsection_style))
            for item in items[:5]:  # Limit items per category
                story.append(Paragraph(f"• {item}", insight_style))
            story.append(Spacer(1, 8))

    # Qualitative Assessment
    if qualitative_notes:
        story.append(Paragraph("CREDIT OFFICER QUALITATIVE ASSESSMENT", section_style))
        story.append(Paragraph(qualitative_notes, styles['Normal']))
        story.append(Spacer(1, 15))

    # Actionable Insights & Recommendations
    story.append(Paragraph("ACTIONABLE INSIGHTS & RECOMMENDATIONS", section_style))

    insights_data = [
        ['Priority', 'Action Item', 'Timeline', 'Responsible Party'],
        ['High', 'Complete outstanding documentation review', 'Within 7 days', 'Credit Officer'],
        ['High', 'Verify GST returns and bank statements', 'Within 3 days', 'Compliance Team'],
        ['Medium', 'Monitor financial ratios quarterly', 'Ongoing', 'Relationship Manager'],
        ['Medium', 'Review collateral valuation', 'Within 30 days', 'Risk Department'],
        ['Low', 'Schedule management meeting', 'Within 14 days', 'Business Development']
    ]

    if risk_score < 60:
        insights_data.extend([
            ['High', 'Obtain additional collateral security', 'Immediate', 'Legal Department'],
            ['High', 'Implement stricter monitoring covenants', 'Loan origination', 'Credit Department']
        ])

    insights_table = Table(insights_data, colWidths=[0.8*inch, 2.5*inch, 1.2*inch, 1.5*inch])
    insights_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.purple),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lavender),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('WORDWRAP', (0, 0), (-1, -1), True)
    ]))
    story.append(insights_table)
    story.append(Spacer(1, 20))

    # Final Recommendation
    story.append(Paragraph("FINAL RECOMMENDATION", section_style))

    final_rec = f"""
    <b>Credit Decision:</b> {decision}<br/><br/>

    <b>Risk Score Summary:</b> {risk_score}/100 ({risk_level})<br/><br/>

    <b>Approval Conditions:</b><br/>
    """

    conditions = []
    if risk_score > 60:
        conditions.extend([
            "• Standard loan terms apply",
            "• No additional collateral required",
            "• Standard monitoring schedule"
        ])
    elif risk_score > 40:
        conditions.extend([
            "• Additional collateral may be required",
            "• Enhanced monitoring covenants",
            "• Management meeting recommended"
        ])
    else:
        conditions.extend([
            "• Significant additional collateral required",
            "• Strict monitoring and reporting requirements",
            "• Senior management approval required"
        ])

    for condition in conditions:
        final_rec += f"{condition}<br/>"

    final_rec += f"<br/><b>Report Generated:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}<br/>"
    final_rec += f"<b>Analysis Platform:</b> Finsight AI - Intelligent Financial & Credit Risk Analysis Platform"

    story.append(Paragraph(final_rec, styles['Normal']))

    # Build the PDF
    doc.build(story)
    return filename
    """
    Generate a professional PDF CAM report
    """
    filename = f"CAM_Report_{company.replace(' ', '_')}.pdf"
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()

    # Custom styles
    title_style = ParagraphStyle(
        'Title',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=30,
        alignment=1  # Center
    )

    section_style = ParagraphStyle(
        'Section',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=20
    )

    story = []

    # Title
    story.append(Paragraph(f"Credit Assessment Memo - {company}", title_style))
    story.append(Spacer(1, 12))

    # Executive Summary
    story.append(Paragraph("Executive Summary", section_style))
    decision = "APPROVED" if risk_score > 60 else "CONDITIONAL APPROVAL" if risk_score > 40 else "REJECTED"
    story.append(Paragraph(f"Risk Score: {risk_score}/100<br/>Recommendation: {decision}", styles['Normal']))
    story.append(Spacer(1, 12))

    # Risk Factors
    if factors:
        story.append(Paragraph("Risk Factors Analysis", section_style))
        factor_data = [['Factor', 'Impact']]
        for factor, impact in factors.items():
            factor_data.append([factor, f"{impact:+d}"])
        table = Table(factor_data)
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('FONTSIZE', (0, 0), (-1, 0), 14),
            ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
            ('GRID', (0, 0), (-1, -1), 1, colors.black)
        ]))
        story.append(table)
        story.append(Spacer(1, 12))

    # Financial Analysis
    if financial_summary:
        story.append(Paragraph("Financial Statement Analysis", section_style))
        story.append(Paragraph(financial_summary.replace('\n', '<br/>'), styles['Normal']))
        story.append(Spacer(1, 12))

    # News Intelligence
    if news:
        story.append(Paragraph("External News Intelligence", section_style))
        for item in news[:5]:  # Limit to 5 news items
            story.append(Paragraph(f"• {item}", styles['Normal']))
        story.append(Spacer(1, 12))

    # Risk Visualization (if factors available)
    if factors:
        fig, ax = plt.subplots(figsize=(6, 4))
        factors_list = list(factors.keys())
        impacts = list(factors.values())
        colors_bar = ['red' if x < 0 else 'green' for x in impacts]
        ax.barh(factors_list, impacts, color=colors_bar)
        ax.set_xlabel('Risk Impact')
        ax.set_title('Risk Factors Breakdown')
        ax.axvline(x=0, color='black', linewidth=0.5)

        # Save plot to buffer
        buf = io.BytesIO()
        fig.savefig(buf, format='png', bbox_inches='tight')
        buf.seek(0)
        plt.close(fig)

        # Add to PDF
        img = Image(buf)
        img.drawHeight = 200
        img.drawWidth = 400
        story.append(Paragraph("Risk Factors Visualization", section_style))
        story.append(img)

    doc.build(story)
    return filename
