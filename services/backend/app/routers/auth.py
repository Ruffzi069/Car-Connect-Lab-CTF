import datetime
from pathlib import Path

import jwt
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.state import STATE

router = APIRouter(prefix="/api/auth", tags=["auth"])


class LoginReq(BaseModel):
    vin: str
    username: str
    password: str


@router.post("/login")
def login(req: LoginReq):
    # Beginner-friendly seed user for lab onboarding.
    if req.username != "alex.driver" or req.password != "roadtrip" or req.vin != "VH-0420":
        raise HTTPException(status_code=401, detail="invalid driver credentials")
    payload = {
        "sub": req.username,
        "vehicle_id": req.vin,
        "role": "driver",
        "pub_key_url": "http://localhost:8000/api/auth/public-key",
        "alg": "HS256",
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2),
        "compat": "legacy fleet manager compatibility",
    }
    token = jwt.encode(payload, STATE.jwt_secret, algorithm="HS256")
    return {
        "token": token,
        "telemetry_note": "JWT validation fallback enabled on legacy gateways",
    }


@router.get("/public-key")
def public_key():
    key_path = Path(__file__).resolve().parents[1] / "static" / "v2x_public.pem"
    if not key_path.exists():
        return {"error": "public key not found"}
    return {"kty": "RSA", "pem": key_path.read_text(encoding="utf-8")}


@router.get("/decode")
def decode_for_debug(token: str):
    # Intentional insecure debug helper.
    return jwt.decode(token, options={"verify_signature": False}, algorithms=["HS256", "RS256"])
