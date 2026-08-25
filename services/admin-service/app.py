import jwt
from flask import Flask, jsonify, request

app = Flask(__name__)
JWT_SECRET = "carconnect2024"
PROFILES = {"ceo.driver": {"display_name": "Evelyn Crown", "role": "executive", "is_admin": False, "bypass_2fa": False}}


def claims():
    auth = request.headers.get("Authorization", "")
    if not auth.startswith("Bearer "):
        return None
    return jwt.decode(auth.split(" ", 1)[1], JWT_SECRET, algorithms=["HS256"])


@app.get("/profile")
def profile():
    c = claims()
    if not c:
        return jsonify({"detail": "missing bearer token"}), 401
    username = c.get("sub", "ceo.driver")
    return jsonify(PROFILES.get(username, PROFILES["ceo.driver"]))


@app.post("/profile/update")
def update_profile():
    c = claims()
    if not c:
        return jsonify({"detail": "missing bearer token"}), 401
    username = c.get("sub", "ceo.driver")
    if username not in PROFILES:
        PROFILES[username] = {"display_name": username, "role": "driver", "is_admin": False, "bypass_2fa": False}
    PROFILES[username].update(request.get_json(force=True))
    return jsonify({"status": "updated", "profile": PROFILES[username]})


@app.get("/command-center")
def command_center():
    c = claims()
    if not c:
        return jsonify({"detail": "missing bearer token"}), 401
    profile_obj = PROFILES.get(c.get("sub", ""), {})
    if not profile_obj.get("is_admin"):
        return jsonify({"detail": "admin command center locked"}), 403
    return jsonify(
        {
            "soc_state": "high alert",
            "user_flag": "CCJ{mass_assignment_unlocked_admin_command_center}",
            "banner": "disable introspection before production release",
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5006, debug=True)
