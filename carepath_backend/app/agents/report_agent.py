import pandas as pd

def generate_dashboard_data(user_data, risk, reasons, recommendations):
    report = {
        "Risk Level": risk,
        "Reasons": reasons,
        "Recommendations": recommendations,
        "Vitals": {
            "BP": user_data["bp"],
            "Heart Rate": user_data["heart_rate"],
            "SpO2": user_data["spo2"]
        }
    }
    return report
