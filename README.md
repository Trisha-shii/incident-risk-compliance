# 🛡 Incident Risk & Compliance Management System

A web-based Security Incident Management application designed to simulate real-world
GRC (Governance, Risk & Compliance) workflows.  
The system allows logging, tracking, analyzing, and managing security incidents with
risk scoring, compliance mapping, analytics, and role-based access control.

---

## 🚀 Key Features

### 🔐 Incident Logging
- Log security incidents with category, likelihood, and impact
- Automatic severity and risk level calculation (Low / Medium / High / Critical)

### 📊 Risk Analytics
- Dashboard risk distribution summary
- Incident trend analysis (incidents per day)

### 🛡 Compliance Mapping
- Maps incidents to **ISO 27001** and **NIST CSF** controls
- Category-based compliance references

### 👥 Role-Based Access Control (RBAC)
- **Admin**: Full access (close incidents)
- **Analyst**: Read-only access
- Secure login & session handling

### 🔄 Incident Lifecycle Management
- Open → Closed status tracking
- Closure timestamp logging

### 📁 Data Persistence
- CSV-based storage (lightweight, transparent, audit-friendly)
- Export incidents as CSV

---

## 🧰 Tech Stack

- **Backend:** Python, Flask
- **Frontend:** HTML (Jinja2 templates)
- **Data Storage:** CSV
- **Security Concepts:** GRC, Risk Scoring, Incident Response
- **Deployment:** Render (Gunicorn)

---

## 🖥 How to Run Locally

```bash
pip install -r requirements.txt
python app.py
