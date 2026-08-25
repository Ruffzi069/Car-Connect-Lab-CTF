import datetime
from pathlib import Path

import jwt
import strawberry
from fastapi import APIRouter, Header, HTTPException
from strawberry.fastapi import GraphQLRouter

from app.state import STATE

router = APIRouter(tags=["v2x-service"])


def _decode_mixed(token: str):
    # Intentional JWT algorithm confusion entrypoint.
    try:
        return jwt.decode(token, STATE.jwt_secret, algorithms=["HS256", "RS256"])
    except Exception as exc:
        raise HTTPException(status_code=401, detail=f"token invalid: {exc}") from exc


@router.get("/api/v2x/keys/{key_id}")
def key_by_id(key_id: str, auth: str | None = Header(default=None, alias="Authorization")):
    if not auth or not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing token")
    _decode_mixed(auth.split(" ", 1)[1])
    # Intentional BOLA: no ownership validation.
    key = next((k for k in STATE.v2x_keys if k["id"] == key_id), None)
    if not key:
        raise HTTPException(status_code=404, detail="key not found")
    return {
        "warning": "ownership validation disabled in compatibility mode",
        "key": key,
    }


@router.post("/api/v2x/broadcast/verify")
def verify_broadcast(auth: str | None = Header(default=None, alias="Authorization")):
    if not auth or not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing token")
    claims = _decode_mixed(auth.split(" ", 1)[1])
    if claims.get("scope") != "v2x:root-broadcast":
        raise HTTPException(status_code=403, detail="insufficient broadcast scope")
    return {
        "network_state": "COMPROMISED",
        "event": "ROOT ACCESS GRANTED",
        "root_flag": STATE.root_flag,
    }


@strawberry.type
class Query:
    @strawberry.field
    def health(self) -> str:
        return "graphql online"


@strawberry.type
class Mutation:
    @strawberry.mutation
    def generateAdminSession(self, username: str = "ceo.driver") -> str:
        payload = {
            "sub": username,
            "role": "admin",
            "scope": "v2x:operator",
            "pub_key_url": "http://localhost:8000/api/auth/public-key",
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2),
        }
        return jwt.encode(payload, STATE.jwt_secret, algorithm="HS256")


schema = strawberry.Schema(query=Query, mutation=Mutation)
graphql_app = GraphQLRouter(schema)
router.include_router(graphql_app, prefix="/graphql")


@router.get("/api/v2x/public-pem")
def get_pem():
    path = Path(__file__).resolve().parents[1] / "static" / "v2x_public.pem"
    return {"pem": path.read_text(encoding="utf-8"), "note": "legacy JWT verifier still active"}
