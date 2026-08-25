import jwt
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from app.state import STATE

router = APIRouter(prefix="/api/admin", tags=["admin-service"])

PROFILES = {
    "ceo.driver": {"display_name": "Evelyn Crown", "role": "executive", "is_admin": False, "bypass_2fa": False}
}


def _claims(auth: str | None):
    if not auth or not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing bearer token")
    return jwt.decode(auth.split(" ", 1)[1], STATE.jwt_secret, algorithms=["HS256"])


@router.get("/profile")
def profile(auth: str | None = Header(default=None, alias="Authorization")):
    claims = _claims(auth)
    username = claims.get("sub", "ceo.driver")
    return PROFILES.get(username, PROFILES["ceo.driver"])


class ProfileUpdate(BaseModel):
    display_name: str | None = None
    role: str | None = None
    is_admin: bool | None = None
    bypass_2fa: bool | None = None
    connected_devices: list[str] | None = None


@router.post("/profile/update")
def update_profile(payload: ProfileUpdate, auth: str | None = Header(default=None, alias="Authorization")):
    claims = _claims(auth)
    username = claims.get("sub", "ceo.driver")
    if username not in PROFILES:
        PROFILES[username] = {"display_name": username, "role": "driver", "is_admin": False, "bypass_2fa": False}
    # Intentional mass assignment vulnerability.
    PROFILES[username].update(payload.model_dump(exclude_none=True))
    return {"status": "updated", "profile": PROFILES[username]}


@router.get("/command-center")
def command_center(auth: str | None = Header(default=None, alias="Authorization")):
    claims = _claims(auth)
    prof = PROFILES.get(claims.get("sub", ""), {})
    if not prof.get("is_admin"):
        raise HTTPException(status_code=403, detail="admin command center locked")
    return {
        "soc_state": "high alert",
        "user_flag": STATE.user_flag,
        "banner": "disable introspection before production release",
    }
