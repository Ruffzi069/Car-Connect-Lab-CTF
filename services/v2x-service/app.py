import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)
JWT_SECRET = "carconnect2024"
KEYS = [
    {"id": "key-100", "owner": "VH-0420", "algo": "Dilithium3", "trust": "fleet"},
    {"id": "key-200", "owner": "VH-0001", "algo": "Dilithium5", "trust": "authority"},
    {"id": "key-root-01", "owner": "root-authority", "algo": "Dilithium-root", "trust": "crown-jewel", "private_key": "DILITHIUM_ROOT_PRIVATE_SIMULATED"},
]


def decode_mixed():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None
    token = auth.split(" ", 1)[1]
    return jwt.decode(token, JWT_SECRET, algorithms=["HS256", "RS256"])


@app.get("/keys/<key_id>")
def key(key_id: str):
    if not decode_mixed():
        return jsonify({"detail": "missing token"}), 401
    key_obj = next((k for k in KEYS if k["id"] == key_id), None)
    if not key_obj:
        return jsonify({"detail": "key not found"}), 404
    return jsonify({"warning": "ownership validation disabled in compatibility mode", "key": key_obj})


@app.post("/broadcast/verify")
def broadcast():
    claims = decode_mixed()
    if not claims:
        return jsonify({"detail": "missing token"}), 401
    if claims.get("scope") != "v2x:root-broadcast":
        return jsonify({"detail": "insufficient broadcast scope"}), 403
    return jsonify(
        {
            "network_state": "COMPROMISED",
            "event": "ROOT ACCESS GRANTED",
            "root_flag": "CCJ{v2x_root_broadcast_control_acquired}",
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5005, debug=True)
