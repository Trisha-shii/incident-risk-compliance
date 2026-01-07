COMPLIANCE_MAPPING = {
    "Phishing": {
        "ISO 27001": "A.7.2.2 – Information security awareness",
        "NIST": "PR.AT-1"
    },
    "Malware": {
        "ISO 27001": "A.12.2.1 – Controls against malware",
        "NIST": "PR.IP-12"
    },
    "Data Breach": {
        "ISO 27001": "A.16.1.1 – Incident management responsibilities",
        "NIST": "RS.MI-1"
    },
    "Unauthorized Access": {
        "ISO 27001": "A.9.1.2 – Access control",
        "NIST": "PR.AC-1"
    }
}

def get_compliance(category):
    return COMPLIANCE_MAPPING.get(category, {})
