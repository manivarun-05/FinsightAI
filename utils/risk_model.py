"""
Risk Model Module
Advanced credit risk assessment and modeling with Five Cs framework
"""
import re

def calculate_risk(text, financial_summary=None, qualitative_notes=None, news_data=None):
    """
    Calculate comprehensive risk score based on Five Cs of Credit
    Returns score, factors, and detailed analysis
    """
    base_score = 50
    factors = {}
    five_cs_analysis = {
        "Character": {"score": 50, "factors": [], "weight": 0.25},
        "Capacity": {"score": 50, "factors": [], "weight": 0.25},
        "Capital": {"score": 50, "factors": [], "weight": 0.20},
        "Collateral": {"score": 50, "factors": [], "weight": 0.15},
        "Conditions": {"score": 50, "factors": [], "weight": 0.15}
    }

    text_lower = text.lower()
    summary_lower = financial_summary.lower() if financial_summary else ""
    news_lower = " ".join(news_data).lower() if news_data else ""

    # 1. CHARACTER (Promoter Reputation & Management Quality)
    char_score = 50

    # Promoter litigation
    if re.search(r'\b(litigation|lawsuit|court|case)\b', text_lower) or 'legal' in news_lower:
        char_score -= 25
        five_cs_analysis["Character"]["factors"].append("Legal disputes found")
        factors["Legal Issues"] = -25

    # Management changes
    if 'resignation' in news_lower or 'change' in news_lower:
        char_score -= 15
        five_cs_analysis["Character"]["factors"].append("Management instability")
        factors["Management Changes"] = -15

    # Regulatory actions
    if 'rbi' in news_lower or 'sebi' in news_lower or 'regulatory' in news_lower:
        char_score -= 20
        five_cs_analysis["Character"]["factors"].append("Regulatory scrutiny")
        factors["Regulatory Issues"] = -20

    # Promoter reputation
    if 'fraud' in news_lower or 'scam' in news_lower:
        char_score -= 30
        five_cs_analysis["Character"]["factors"].append("Fraud allegations")
        factors["Fraud History"] = -30

    five_cs_analysis["Character"]["score"] = max(0, min(100, char_score))

    # 2. CAPACITY (Ability to repay)
    cap_score = 50

    # Revenue trends
    if re.search(r'\b(growth|increase|profit)\b', text_lower):
        cap_score += 20
        five_cs_analysis["Capacity"]["factors"].append("Strong revenue growth")
        factors["Revenue Growth"] = 20

    if re.search(r'\b(loss|decline|decrease)\b', text_lower):
        cap_score -= 25
        five_cs_analysis["Capacity"]["factors"].append("Revenue decline")
        factors["Revenue Decline"] = -25

    # Debt service capacity
    if re.search(r'\b(debt|liability|loan)\b', text_lower) and 'high' in text_lower:
        cap_score -= 15
        five_cs_analysis["Capacity"]["factors"].append("High debt burden")
        factors["High Debt Burden"] = -15

    # Operational efficiency
    if 'efficiency' in text_lower or 'productivity' in text_lower:
        cap_score += 10
        five_cs_analysis["Capacity"]["factors"].append("Operational efficiency")
        factors["Operational Efficiency"] = 10

    five_cs_analysis["Capacity"]["score"] = max(0, min(100, cap_score))

    # 3. CAPITAL (Financial Strength)
    capital_score = 50

    # Asset quality
    if re.search(r'\b(asset|equity)\b', text_lower):
        capital_score += 15
        five_cs_analysis["Capital"]["factors"].append("Strong asset base")
        factors["Strong Assets"] = 15

    # Financial stability
    if 'stable' in text_lower or 'consistent' in text_lower:
        capital_score += 10
        five_cs_analysis["Capital"]["factors"].append("Financial stability")
        factors["Financial Stability"] = 10

    # Capital adequacy
    if 'capital' in text_lower and 'adequate' in text_lower:
        capital_score += 15
        five_cs_analysis["Capital"]["factors"].append("Adequate capital")
        factors["Capital Adequacy"] = 15

    five_cs_analysis["Capital"]["score"] = max(0, min(100, capital_score))

    # 4. COLLATERAL (Security for loan)
    coll_score = 50

    # Asset-backed security
    if 'property' in text_lower or 'land' in text_lower or 'machinery' in text_lower:
        coll_score += 20
        five_cs_analysis["Collateral"]["factors"].append("Tangible assets available")
        factors["Tangible Assets"] = 20

    # Inventory/Receivables
    if 'inventory' in text_lower or 'receivables' in text_lower:
        coll_score += 10
        five_cs_analysis["Collateral"]["factors"].append("Working capital assets")
        factors["Working Capital"] = 10

    five_cs_analysis["Collateral"]["score"] = max(0, min(100, coll_score))

    # 5. CONDITIONS (Economic & Industry Factors)
    cond_score = 50

    # Sector headwinds
    if 'recession' in news_lower or 'slowdown' in news_lower:
        cond_score -= 20
        five_cs_analysis["Conditions"]["factors"].append("Economic slowdown")
        factors["Economic Slowdown"] = -20

    # Regulatory changes
    if 'regulation' in news_lower or 'policy' in news_lower:
        cond_score -= 15
        five_cs_analysis["Conditions"]["factors"].append("Regulatory changes")
        factors["Regulatory Changes"] = -15

    # Industry trends
    if 'growth' in news_lower and 'industry' in news_lower:
        cond_score += 15
        five_cs_analysis["Conditions"]["factors"].append("Positive industry trends")
        factors["Industry Growth"] = 15

    five_cs_analysis["Conditions"]["score"] = max(0, min(100, cond_score))

    # Incorporate qualitative notes
    if qualitative_notes:
        notes_lower = qualitative_notes.lower()
        if 'strong' in notes_lower or 'good' in notes_lower:
            for c in five_cs_analysis.values():
                c["score"] = min(100, c["score"] + 5)
            factors["Qualitative Assessment"] = 10
        elif 'weak' in notes_lower or 'concern' in notes_lower:
            for c in five_cs_analysis.values():
                c["score"] = max(0, c["score"] - 5)
            factors["Qualitative Assessment"] = -10

    # Calculate weighted final score
    final_score = sum(c["score"] * c["weight"] for c in five_cs_analysis.values())
    final_score = max(0, min(100, final_score))

    return final_score, factors, five_cs_analysis

def generate_loan_recommendation(risk_score, financial_data, five_cs_analysis):
    """
    Generate specific loan amount and interest rate recommendations
    """
    # Base loan amount calculation (simplified model)
    base_amount = 5000000  # 50 lakhs base

    # Adjust based on risk score
    if risk_score > 80:
        amount_multiplier = 2.0
        interest_rate = 8.5
        risk_premium = 0.5
    elif risk_score > 60:
        amount_multiplier = 1.5
        interest_rate = 10.5
        risk_premium = 1.5
    elif risk_score > 40:
        amount_multiplier = 1.0
        interest_rate = 12.5
        risk_premium = 2.5
    else:
        amount_multiplier = 0.5
        interest_rate = 15.0
        risk_premium = 4.0

    recommended_amount = base_amount * amount_multiplier

    # Adjust based on Five Cs
    capacity_score = five_cs_analysis["Capacity"]["score"]
    capital_score = five_cs_analysis["Capital"]["score"]

    if capacity_score > 70 and capital_score > 70:
        recommended_amount *= 1.2
        interest_rate -= 0.5
    elif capacity_score < 40 or capital_score < 40:
        recommended_amount *= 0.8
        interest_rate += 1.0

    # Format as Indian Rupees
    amount_str = f"₹{recommended_amount:,.0f}"
    rate_str = f"{interest_rate:.1f}%"

    reasoning = f"""
    Loan Amount: {amount_str}
    Interest Rate: {rate_str} (including {risk_premium:.1f}% risk premium)

    Reasoning:
    - Risk Score: {risk_score}/100
    - Capacity Score: {capacity_score}/100
    - Capital Score: {capital_score}/100
    - Base amount adjusted by {amount_multiplier:.1f}x based on overall risk profile
    """

    return {
        "amount": recommended_amount,
        "interest_rate": interest_rate,
        "risk_premium": risk_premium,
        "reasoning": reasoning.strip()
    }