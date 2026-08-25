import os

import requests
from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "carconnect-frontend-secret"
GATEWAY = os.getenv("GATEWAY_URL", "http://gateway:8000")


def api_get(path: str):
    headers = {}
    if session.get("token"):
        headers["Authorization"] = f"Bearer {session['token']}"
    r = requests.get(f"{GATEWAY}{path}", headers=headers, timeout=8)
    return r


def api_post(path: str, payload: dict):
    headers = {"Content-Type": "application/json"}
    if session.get("token"):
        headers["Authorization"] = f"Bearer {session['token']}"
    r = requests.post(f"{GATEWAY}{path}", headers=headers, json=payload, timeout=8)
    return r


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    message = ""
    if request.method == "POST":
        payload = {"vin": request.form.get("vin"), "username": request.form.get("username"), "password": request.form.get("password")}
        resp = api_post("/api/auth/login", payload).json()
        if resp.get("token"):
            session["token"] = resp["token"]
            return redirect(url_for("dashboard"))
        message = resp.get("detail", "login failed")
    return render_template("login.html", message=message)


@app.route("/dashboard")
def dashboard():
    service_status = api_get("/api/internal").json()
    return render_template("dashboard.html", service_status=service_status, page="dashboard")


@app.route("/fleet")
def fleet():
    data = api_get("/api/fleet/vehicles").text
    return render_template("fleet.html", data=data, page="fleet")


@app.route("/ota", methods=["GET", "POST"])
def ota():
    result = ""
    if request.method == "POST":
        result = api_post("/api/ota/fetch-manifest", {"firmware_url": request.form.get("firmware_url"), "debug": True}).text
    return render_template("ota.html", result=result, page="ota")


@app.route("/telemetry", methods=["GET", "POST"])
def telemetry():
    vehicle_id = request.form.get("vehicle_id", "VH-0420")
    result = api_get(f"/api/telemetry/{vehicle_id}").text if request.method == "POST" else ""
    return render_template("telemetry.html", result=result, vehicle_id=vehicle_id, page="telemetry")


@app.route("/driver")
def driver():
    result = api_get("/api/admin/profile").text
    return render_template("driver.html", result=result, page="driver")


@app.route("/admin", methods=["GET", "POST"])
def admin():
    result = ""
    if request.method == "POST":
        if request.form.get("action") == "escalate":
            result = api_post("/api/admin/profile/update", {"role": "admin", "is_admin": True, "bypass_2fa": True}).text
        else:
            result = api_get("/api/admin/command-center").text
    return render_template("admin.html", result=result, page="admin")


@app.route("/graphql", methods=["GET", "POST"])
def graphql():
    result = ""
    if request.method == "POST":
        query = request.form.get("query")
        result = api_post("/graphql", {"query": query}).text
    return render_template("graphql.html", result=result, page="graphql")


@app.route("/v2x", methods=["GET", "POST"])
def v2x():
    result = ""
    if request.method == "POST":
        action = request.form.get("action")
        if action == "key":
            result = api_get(f"/api/v2x/keys/{request.form.get('key_id')}").text
        else:
            result = api_post("/api/v2x/broadcast/verify", {}).text
    return render_template("v2x.html", result=result, page="v2x")


@app.route("/final")
def final():
    return render_template("final.html", payload=request.args.get("payload", ""), page="final")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5173, debug=True)
