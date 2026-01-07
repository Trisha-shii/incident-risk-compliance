from flask import Flask, render_template, request, redirect, session
import csv
import os
from datetime import datetime

from incident_engine import create_incident
from compliance_map import get_compliance
from auth import authenticate   # 🔐 NEW

app = Flask(__name__)
app.secret_key = "incident-secret-key"  # REQUIRED for sessions

INCIDENT_FILE = "incidents.csv"

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        role = authenticate(username, password)
        if role:
            session["user"] = username
            session["role"] = role
            return redirect("/dashboard")
        else:
            error = "Invalid credentials"

    return render_template("login.html", error=error)


@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")


# ---------------- INCIDENT LOGGER ----------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        title = request.form["title"]
        category = request.form["category"]
        likelihood = request.form["likelihood"]
        impact = request.form["impact"]

        incident = create_incident(title, category, likelihood, impact)

        with open(INCIDENT_FILE, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([
                incident["title"],
                incident["category"],
                incident["likelihood"],
                incident["impact"],
                incident["severity"],
                incident["risk_level"],
                incident["status"],
                incident["date"],
                incident["closed_at"]
            ])

        return redirect("/dashboard")

    return render_template("index.html")


# ---------------- DASHBOARD ----------------
@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/login")

    incidents = []
    stats = {"Low": 0, "Medium": 0, "High": 0, "Critical": 0}
    trends = {}

    filter_risk = request.args.get("risk")
    filter_status = request.args.get("status")

    with open(INCIDENT_FILE, newline="") as file:
        reader = csv.DictReader(file)

        for idx, row in enumerate(reader, start=1):  # start=1 skips header row
            if filter_risk and row["RiskLevel"] != filter_risk:
                continue
            if filter_status and row["Status"] != filter_status:
                continue

            severity = int(row["Severity"])
            risk = row["RiskLevel"]

            stats[risk] += 1

            # 📈 Trend analytics (per day)
            date_only = row["Date"].split(" ")[0]
            trends[date_only] = trends.get(date_only, 0) + 1

            incidents.append({
                "id": idx,
                "Title": row["Title"],
                "Category": row["Category"],
                "Severity": severity,
                "RiskLevel": risk,
                "Status": row["Status"],
                "Date": row["Date"],
                "compliance": get_compliance(row["Category"])
            })

    return render_template(
        "dashboard.html",
        incidents=incidents,
        stats=stats,
        trends=trends,
        role=session.get("role")
    )


# ---------------- CLOSE INCIDENT (ADMIN ONLY) ----------------
@app.route("/close/<int:row_id>")
def close_incident(row_id):
    if session.get("role") != "admin":
        return redirect("/dashboard")

    rows = []

    with open(INCIDENT_FILE, newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if row_id < len(rows):
        rows[row_id][6] = "Closed"
        rows[row_id][8] = datetime.now().strftime("Closed at %Y-%m-%d %H:%M")

    with open(INCIDENT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    return redirect("/dashboard")


# ---------------- EXPORT ----------------
@app.route("/export")
def export():
    return redirect("/static/incidents.csv")


# ---------------- RUN ----------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
