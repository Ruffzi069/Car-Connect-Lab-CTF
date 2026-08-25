import os

import requests
from flask import Flask, Response, jsonify, request
from flask_swagger_ui import get_swaggerui_blueprint

app = Flask(__name__)

SERVICES = {
    "auth": os.getenv("AUTH_SERVICE_URL", "http://auth-service:5001"),
    "vehicle": os.getenv("VEHICLE_SERVICE_URL", "http://vehicle-service:5002"),
    "ota": os.getenv("OTA_SERVICE_URL", "http://ota-service:5003"),
    "graphql": os.getenv("GRAPHQL_SERVICE_URL", "http://graphql-service:5004"),
    "v2x": os.getenv("V2X_SERVICE_URL", "http://v2x-service:5005"),
    "admin": os.getenv("ADMIN_SERVICE_URL", "http://admin-service:5006"),
}


def proxy(method: str, service: str, path: str):
    url = f"{SERVICES[service]}{path}"
    headers = {k: v for k, v in request.headers.items() if k.lower() != "host"}
    payload = request.get_json(silent=True)
    resp = requests.request(method, url, headers=headers, json=payload, params=request.args, timeout=8)
    return Response(resp.content, resp.status_code, resp.headers.items())


@app.route("/robots.txt")
def robots():
    return Response(
        "\n".join(
            [
                "User-agent: *",
                "Allow: /",
                "Disallow: /internal/qa/",
                "# debug builds expose docs internally",
                "Disallow: /api/internal",
                "Disallow: /openapi.json",
            ]
        ),
        mimetype="text/plain",
    )


@app.route("/api/internal")
def internal():
    return jsonify(
        {
            "gateway": "gateway.carconnect.local",
            "auth": "auth-service.internal.carconnect",
            "ota": "ota-service.internal.carconnect",
            "v2x": "v2x-service.internal.carconnect",
            "warning": "legacy auth compatibility mode enabled",
        }
    )


@app.route("/openapi.json")
def openapi():
    return jsonify(
        {
            "openapi": "3.0.3",
            "info": {"title": "CarConnect Gateway API", "version": "2.4-dev"},
            "paths": {
                "/api/auth/login": {"post": {"summary": "Driver login"}},
                "/api/fleet/vehicles": {"get": {"summary": "Fleet map"}},
                "/api/ota/fetch-manifest": {"post": {"summary": "Validate firmware manifest"}},
                "/api/telemetry/<vehicle_id>": {"get": {"summary": "Vehicle telemetry"}},
                "/api/admin/profile/update": {"post": {"summary": "Update profile"}},
                "/graphql": {"post": {"summary": "Engineering graph endpoint"}},
                "/api/v2x/keys/<key_id>": {"get": {"summary": "V2X key lookup"}},
            },
        }
    )


swagger = get_swaggerui_blueprint("/api/docs", "/openapi.json", config={"app_name": "CarConnect Engineering Docs"})
app.register_blueprint(swagger, url_prefix="/api/docs")


@app.route("/api/auth/login", methods=["POST"])
def auth_login():
    return proxy("POST", "auth", "/login")


@app.route("/api/auth/public-key")
def auth_key():
    return proxy("GET", "auth", "/public-key")


@app.route("/api/auth/decode")
def auth_decode():
    return proxy("GET", "auth", "/decode")


@app.route("/api/fleet/vehicles")
def fleet():
    return proxy("GET", "vehicle", "/fleet/vehicles")


@app.route("/api/telemetry/<vehicle_id>")
def telemetry(vehicle_id: str):
    return proxy("GET", "vehicle", f"/telemetry/{vehicle_id}")


@app.route("/api/ota/fetch-manifest", methods=["POST"])
def ota_manifest():
    return proxy("POST", "ota", "/fetch-manifest")


@app.route("/api/admin/profile")
def profile():
    return proxy("GET", "admin", "/profile")


@app.route("/api/admin/profile/update", methods=["POST"])
def profile_update():
    return proxy("POST", "admin", "/profile/update")


@app.route("/api/admin/command-center")
def command_center():
    return proxy("GET", "admin", "/command-center")


@app.route("/graphql", methods=["POST"])
def graphql_proxy():
    return proxy("POST", "graphql", "/graphql")


@app.route("/api/v2x/keys/<key_id>")
def v2x_key(key_id: str):
    return proxy("GET", "v2x", f"/keys/{key_id}")


@app.route("/api/v2x/broadcast/verify", methods=["POST"])
def v2x_broadcast():
    return proxy("POST", "v2x", "/broadcast/verify")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
