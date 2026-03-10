"""
Anomaly Detector Module
Advanced anomaly detection for financial transactions
Detects circular trading, revenue inflation, and other financial irregularities
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
import re

def detect_anomaly(gst_file, bank_file):
    """
    Advanced anomaly detection between GST returns and bank statements
    Detects circular trading, revenue inflation, and other irregularities
    """
    try:
        # Read GST data
        if gst_file.name.endswith('.csv'):
            gst_df = pd.read_csv(gst_file)
        else:
            gst_df = pd.read_excel(gst_file)

        # Read bank data
        if bank_file.name.endswith('.csv'):
            bank_df = pd.read_csv(bank_file)
        else:
            bank_df = pd.read_excel(bank_file)

        # Standardize column names
        gst_df.columns = gst_df.columns.str.lower()
        bank_df.columns = bank_df.columns.str.lower()

        # Find amount columns
        gst_amount_col = None
        bank_amount_col = None

        for col in gst_df.columns:
            if 'amount' in col or 'value' in col or 'total' in col:
                gst_amount_col = col
                break

        for col in bank_df.columns:
            if 'amount' in col or 'debit' in col or 'credit' in col or 'value' in col:
                bank_amount_col = col
                break

        if gst_amount_col is None or bank_amount_col is None:
            return 0, 0, "Error: Could not identify amount columns"

        # Calculate totals
        gst_total = gst_df[gst_amount_col].sum()
        bank_total = bank_df[bank_amount_col].sum()

        # Advanced anomaly detection
        anomalies = []

        # 1. Revenue Inflation Check
        revenue_ratio = gst_total / bank_total if bank_total > 0 else float('inf')
        if revenue_ratio > 1.5:
            anomalies.append("Potential Revenue Inflation: GST turnover significantly higher than bank inflows")
        elif revenue_ratio < 0.5:
            anomalies.append("Revenue Underreporting: GST turnover much lower than bank inflows")

        # 2. Circular Trading Detection
        # Look for patterns of frequent small transactions
        if len(gst_df) > 10:
            gst_amounts = gst_df[gst_amount_col].values.reshape(-1, 1)
            iso_forest = IsolationForest(contamination=0.1, random_state=42)
            outliers = iso_forest.fit_predict(gst_amounts)
            outlier_count = sum(outliers == -1)
            if outlier_count > len(gst_df) * 0.3:
                anomalies.append("Circular Trading Suspected: Unusual transaction patterns detected")

        # 3. GST vs Bank Timing Analysis
        if 'date' in gst_df.columns and 'date' in bank_df.columns:
            try:
                gst_df['date'] = pd.to_datetime(gst_df['date'])
                bank_df['date'] = pd.to_datetime(bank_df['date'])

                gst_monthly = gst_df.groupby(gst_df['date'].dt.month)[gst_amount_col].sum()
                bank_monthly = bank_df.groupby(bank_df['date'].dt.month)[bank_amount_col].sum()

                monthly_correlation = gst_monthly.corr(bank_monthly) if len(gst_monthly) > 1 else 0
                if monthly_correlation < 0.3:
                    anomalies.append("Timing Mismatch: GST and bank transaction patterns don't correlate")
            except:
                pass  # Skip timing analysis if date parsing fails

        # 4. Round Number Analysis (common in circular trading)
        gst_round_numbers = sum(1 for amt in gst_df[gst_amount_col] if amt % 1000 == 0)
        round_ratio = gst_round_numbers / len(gst_df) if len(gst_df) > 0 else 0
        if round_ratio > 0.7:
            anomalies.append("Round Number Pattern: High frequency of round-number transactions")

        # Determine risk status
        if len(anomalies) == 0:
            risk_status = "Low Risk - No anomalies detected"
        elif len(anomalies) == 1:
            risk_status = "Medium Risk - Minor anomalies found"
        else:
            risk_status = "High Risk - Multiple anomalies detected"

        return gst_total, bank_total, f"{risk_status}\n" + "\n".join(f"• {a}" for a in anomalies)

    except Exception as e:
        return 0, 0, f"Error in anomaly detection: {str(e)}"

