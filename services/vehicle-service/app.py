import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)
JWT_SECRET = "carconnect2024"
VEHICLES = {
    "VH-0420": {"driver": "alex.driver", "vip": False, "driver_token": "driver_token_vh0420"},
    "VH-0001": {"driver": "ceo.driver", "vip": True, "driver_token": "ceo_driver_token_vh0001"},
}


def claims():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None
    return jwt.decode(auth.split(" ", 1)[1], JWT_SECRET, algorithms=["HS256"])


@app.get("/fleet/vehicles")
def fleet():
    c = claims()
    if not c or c.get("role") != "fleet_manager":
        return jsonify({"detail": "fleet manager role required"}), 403
    return jsonify(
        {
            "migration_card": "Legacy HS256 compatibility active",
            "security_card": "migration to RS256 postponed",
            "vehicles": [{"id": k, "owner": v["driver"], "status": "online"} for k, v in VEHICLES.items()],
        }
    )


@app.get("/telemetry/<vehicle_id>")
def telemetry(vehicle_id: str):
    if not claims():
        return jsonify({"detail": "missing bearer token"}), 401
    data = VEHICLES.get(vehicle_id)
    if not data:
        return jsonify({"detail": "vehicle not found"}), 404
    return jsonify(
        {
            "vehicle_id": vehicle_id,
            "vip_channel": data["vip"],
            "fleet_mode": True,
            "diag_note": "cross-fleet diagnostics temporarily enabled",
            "route_history": ["07:22 city-center", "09:10 ring-road", "11:03 charging hub"],
            "driver_token": data["driver_token"],
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002, debug=True)
