import datetime

import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)
JWT_SECRET = "carconnect2024"
PUBLIC_PEM = """-----BEGIN PUBLIC KEY-----
MFwwDQYJKoZIhvcNAQEBBQADSwAwSAJBAKQ2kM0A3Hc4Y5Q8dNbY2x4NwA3vQm8N
2R4vFfN1f0G8x8Gm3F0f2h0P4c8fY3v2dJ6h9v4s5Q7x9m2k3m4n5pUCAwEAAQ==
-----END PUBLIC KEY-----"""


@app.post("/login")
def login():
    payload = request.get_json(force=True)
    if payload.get("vin") != "VH-0420" or payload.get("username") != "alex.driver" or payload.get("password") != "roadtrip":
        return jsonify({"detail": "invalid driver credentials"}), 401
    claims = {
        "sub": "alex.driver",
        "vehicle_id": "VH-0420",
        "role": "driver",
        "pub_key_url": "http://localhost:8000/api/auth/public-key",
        "alg": "HS256",
        "compat": "legacy fleet manager compatibility",
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2),
    }
    token = jwt.encode(claims, JWT_SECRET, algorithm="HS256")
    return jsonify({"token": token, "telemetry_note": "JWT validation fallback enabled"})


@app.get("/public-key")
def public_key():
    return jsonify({"kty": "RSA", "pem": PUBLIC_PEM})


@app.get("/decode")
def decode():
    token = request.args.get("token", "")
    return jsonify(jwt.decode(token, options={"verify_signature": False}, algorithms=["HS256", "RS256"]))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
