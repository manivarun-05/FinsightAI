"""
PDF Parser Module
Handles parsing and extraction of data from PDF documents
Advanced extraction for Indian financial documents
"""
import pdfplumber
import pandas as pd
import re
from io import BytesIO

def extract_text(uploaded_file):
    """
    Extract text from uploaded PDF, TXT, or CSV files
    Enhanced for Indian financial documents
    """
    if uploaded_file is None:
        return ""

    file_type = uploaded_file.type

    if file_type == "application/pdf":
        # Extract from PDF
        with pdfplumber.open(BytesIO(uploaded_file.getvalue())) as pdf:
            text = ""
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

            # Enhanced extraction for Indian financial documents
            # Look for common Indian financial terms
            indian_terms = {
                'revenue': r'(?:revenue|turnover|sales).*?(?:rs\.?|₹|inr)\s*[\d,]+(?:\s*(?:crore|lakh|thousand))?',
                'profit': r'(?:profit|net.*profit|pat).*?(?:rs\.?|₹|inr)\s*[\d,]+(?:\s*(?:crore|lakh|thousand))?',
                'debt': r'(?:debt|borrowing|loan).*?(?:rs\.?|₹|inr)\s*[\d,]+(?:\s*(?:crore|lakh|thousand))?',
                'assets': r'(?:total.*assets|assets).*?(?:rs\.?|₹|inr)\s*[\d,]+(?:\s*(?:crore|lakh|thousand))?',
                'liabilities': r'(?:total.*liabilities|liabilities).*?(?:rs\.?|₹|inr)\s*[\d,]+(?:\s*(?:crore|lakh|thousand))?',
                'gst': r'gst.*?(?:number|registration).*?[\d\w]+',
                'cin': r'cin.*?[\d\w]+',
                'director': r'(?:director|md|ceo).*?[\w\s]+',
                'litigation': r'(?:case|lawsuit|litigation|court).*?(?:filed|pending|disposed)',
                'default': r'(?:default|wilful.*default|npa|non.*performing)',
                'regulatory': r'(?:rbi|sebi|ministry|government).*?(?:notice|order|directive)'
            }

            extracted_data = {}
            for key, pattern in indian_terms.items():
                matches = re.findall(pattern, text, re.IGNORECASE)
                if matches:
                    extracted_data[key] = matches[:3]  # Limit to first 3 matches

            # Add structured extraction summary
            summary = f"EXTRACTED FINANCIAL DATA:\n"
            for key, values in extracted_data.items():
                summary += f"{key.upper()}: {', '.join(values)}\n"

            return summary + "\n\nFULL TEXT:\n" + text

    elif file_type in ["text/plain", "text/csv"]:
        # Handle text files
        content = uploaded_file.getvalue().decode('utf-8')
        return content

    else:
        return f"Unsupported file type: {file_type}"

    return filename