import os
import json
import re

def analyze_financials(text, use_ai=True, api_key=None):
    """
    Analyze financial documents using Grok (X.AI) intelligence.
    Returns structured JSON with key financial metrics and professional summary.
    """
    
    if use_ai and api_key:
        try:
            from openai import OpenAI
            
            # Use Grok via OpenAI-compatible API
            client = OpenAI(
                api_key=api_key,
                base_url="https://api.x.ai/v1",
            )
            model = "grok-2-1212"

            prompt = f"""
            Analyze the following financial document and extract key financial metrics.
            Provide a structured analysis in JSON format with the following fields:
            - revenue: Annual revenue amount string (e.g., "₹87,50,000")
            - profit: Net profit amount string (e.g., "₹12,40,000")
            - total_debt: Total debt obligations
            - total_assets: Total company assets
            - total_liabilities: Total liabilities
            - key_ratios: {{ "current_ratio": 1.5, "debt_to_equity": 0.5, "return_on_assets": 8.5 }}
            - summary: Professional 2-3 sentence analysis of the entity's creditworthiness.

            Document:
            {text[:4000]}

            Return ONLY raw JSON. No markdown blocks.
            """

            response = client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are an expert Credit Analyst. You output raw JSON only."},
                    {"role": "user", "content": prompt}
                ]
            )

            result = response.choices[0].message.content.strip()
            # Clean possible markdown
            if "```" in result:
                result = result.split("```")[1].split("```")[0].replace("json", "").strip()

            try:
                parsed = json.loads(result)
                return parsed
            except json.JSONDecodeError:
                return result

        except Exception as e:
            print(f"Grok Analysis failed: {str(e)}")
            return analyze_financials_fallback(text)
    
    # Use fallback extraction
    return analyze_financials_fallback(text)

def analyze_financials_fallback(text):
    """
    Fallback financial analysis using advanced heuristic extraction
    Works without OpenAI API key using deterministic pattern matching
    """
    text_lower = text.lower()
    
    # helper for cleaner number parsing
    def parse_number(s):
        if not s: return 0
        try:
            # Handle parentheses for negative numbers
            clean_s = s.replace(',', '').replace('(', '').replace(')', '')
            return float(clean_s)
        except:
            return 0

    # Enhanced regex patterns with stricter matching and cross-line support
    patterns = {
        'revenue': r'\b(?:total revenue|total income|revenue|turnover|sales)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'profit': r'\b(?:net profit|profit after tax|pat|net income)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'ebitda': r'\b(?:ebitda|operating profit)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'assets': r'\b(?:total assets)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'liabilities': r'\b(?:total liabilities)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'current_assets': r'\b(?:total current assets|current assets)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'current_liabilities': r'\b(?:total current liabilities|current liabilities)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'equity': r'\b(?:total equity|shareholders equity)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)',
        'debt': r'\b(?:total debt|total borrowings|long-term loans|short-term loans)\b[\s\S]*?₹\s*([\d,]+(?:\.\d{2})?)'
    }

    extracted_raw = {}
    for key, pattern in patterns.items():
        matches = re.findall(pattern, text_lower)
        if matches:
            if key == 'debt' and len(matches) > 1:
                # Sum debt components if total isn't immediately clear
                extracted_raw[key] = sum(parse_number(m) for m in matches)
            else:
                extracted_raw[key] = parse_number(matches[0])
        else:
            extracted_raw[key] = 0

    # Format for display
    def fmt_currency(val):
        return f"₹{val:,.0f}" if val > 0 else "Analysis pending"

    # Calculate Ratios
    ratios = {
        "current_ratio": 0.0,
        "debt_to_equity": 0.0,
        "return_on_assets": 0.0
    }
    
    if extracted_raw['current_liabilities'] > 0:
        ratios['current_ratio'] = round(extracted_raw['current_assets'] / extracted_raw['current_liabilities'], 2)
    
    if extracted_raw['equity'] > 0:
        ratios['debt_to_equity'] = round(extracted_raw['debt'] / extracted_raw['equity'], 2)
        
    if extracted_raw['assets'] > 0:
        ratios['return_on_assets'] = round((extracted_raw['profit'] / extracted_raw['assets']) * 100, 2)

    # Generate professional summary
    score = 0
    if extracted_raw['profit'] > 0: score += 1
    if ratios['current_ratio'] >= 1.2: score += 1
    if ratios['debt_to_equity'] < 2.0: score += 1
    
    health = "Strong" if score >= 3 else "Stable" if score >= 2 else "Requires Review"
    
    summary = f"Local heuristic analysis indicates a {health} financial position. "
    if extracted_raw['profit'] > 0:
        summary += f"The entity is profitable with a net margin profile. "
    else:
        summary += "Profitability metrics are reserved pending deeper audit. "
    
    if ratios['current_ratio'] > 0:
        status = "healthy" if ratios['current_ratio'] > 1 else "tight"
        summary += f"Liquidity position appears {status} (CR: {ratios['current_ratio']})."

    return {
        "revenue": fmt_currency(extracted_raw['revenue']),
        "profit": fmt_currency(extracted_raw['profit']),
        "total_debt": fmt_currency(extracted_raw['debt']),
        "total_assets": fmt_currency(extracted_raw['assets']),
        "total_liabilities": fmt_currency(extracted_raw['liabilities']),
        "key_ratios": ratios,
        "summary": summary,
        "extraction_method": "IntelliParser™ Local Analysis Engine (Deterministic Mode)"
    }