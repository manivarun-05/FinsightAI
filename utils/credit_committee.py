import json

def credit_committee(risk_score, financial_data=None, five_cs=None, api_key=None):
    """
    Simulate a Credit Committee review using Grok (X.AI).
    Provides perspectives from a Financial Analyst, Risk Officer, and Sector Expert.
    """
    
    # Rule-based fallback
    def get_fallback():
        opinions = {}
        if risk_score < 40:
            opinions["Financial Analyst"] = "High financial risk detected based on current liquidity and leverage metrics."
            opinions["Risk Officer"] = "Critical risk level. Recommend immediate rejection unless substantial collateral is provided."
            opinions["Sector Expert"] = "Sector headwinds and entity-specific weaknesses suggest low resilience."
        elif risk_score < 60:
            opinions["Financial Analyst"] = "Financials appear stable but require close monitoring of working capital."
            opinions["Risk Officer"] = "Moderate risk. Recommend conditional approval with monthly covenants."
            opinions["Sector Expert"] = "Neutral outlook. The entity maintains a fair position relative to peers."
        else:
            opinions["Financial Analyst"] = "Strong financial profile with healthy debt service coverage."
            opinions["Risk Officer"] = "Risk is well within acceptable limits for a primary lender."
            opinions["Sector Expert"] = "Positive sector outlook. Entity is well-positioned for growth."
        
        decision = "Approve" if risk_score > 60 else "Conditional" if risk_score > 40 else "Reject"
        return opinions, decision

    if not api_key:
        return get_fallback()

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
        
        prompt = f"""
        Act as a Credit Committee for a high-stakes commercial bank. 
        Review the following credit assessment and provide 3 expert opinions.
        
        DATA:
        - Overall Risk Score: {risk_score}/100
        - Financial Metrics: {json.dumps(financial_data)}
        - Five Cs Analysis: {json.dumps(five_cs)}
        
        ROLES TO SIMULATE:
        1. Financial Analyst: Focus on debt service, ratios, and cash flow.
        2. Risk Officer: Focus on security, collateral, and probability of default.
        3. Sector Expert: Focus on market position and macroeconomic conditions.
        
        FORMAT: Return a JSON object with keys: "Financial Analyst", "Risk Officer", "Sector Expert" and a "Decision" (Approve/Conditional/Reject).
        Keep comments professional, concise, and technical.
        """
        
        response = client.chat.completions.create(
            model="grok-2-1212",
            messages=[
                {"role": "system", "content": "You are a professional Credit Committee. Return raw JSON only."},
                {"role": "user", "content": prompt}
            ]
        )
        
        result = response.choices[0].message.content.strip()
        if "```" in result:
            result = result.split("```")[1].split("```")[0].replace("json", "").strip()
            
        parsed = json.loads(result)
        decision = parsed.pop("Decision", "Conditional")
        return parsed, decision
        
    except Exception as e:
        print(f"Committee AI failed: {str(e)}")
        return get_fallback()
