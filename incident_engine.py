from datetime import datetime

def calculate_severity(likelihood, impact):
    return likelihood * impact

def determine_risk_level(severity):
    if severity <= 5:
        return "Low"
    elif severity <= 10:
        return "Medium"
    elif severity <= 15:
        return "High"
    else:
        return "Critical"

def create_incident(title, category, likelihood, impact):
    severity = calculate_severity(int(likelihood), int(impact))

    return {
        "title": title,
        "category": category,
        "likelihood": int(likelihood),
        "impact": int(impact),
        "severity": severity,
        "risk_level": determine_risk_level(severity),
        "status": "Open",
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "closed_at": ""
    }
