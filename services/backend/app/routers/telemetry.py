import jwt
from fastapi import APIRouter, Header, HTTPException

from app.state import STATE

router = APIRouter(tags=["vehicle-service"])


def _claims(auth: str | None):
    if not auth or not auth.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="missing bearer token")
    token = auth.split(" ", 1)[1]
    return jwt.decode(token, STATE.jwt_secret, algorithms=["HS256"])


@router.get("/api/fleet/vehicles")
def fleet(auth: str | None = Header(default=None, alias="Authorization")):
    claims = _claims(auth)
    if claims.get("role") != "fleet_manager":
        raise HTTPException(status_code=403, detail="fleet manager role required")
    return {
        "migration_card": "Legacy HS256 compatibility active",
        "security_card": "migration to RS256 postponed",
        "vehicles": [
            {"id": "VH-0001", "owner": "ceo.driver", "status": "online"},
            {"id": "VH-0420", "owner": "alex.driver", "status": "online"},
            {"id": "VH-0099", "owner": "fleet.ops", "status": "maintenance"},
        ],
    }


@router.get("/api/telemetry/{vehicle_id}")
def telemetry(vehicle_id: str, auth: str | None = Header(default=None, alias="Authorization")):
    _claims(auth)
    vehicle = STATE.vehicles.get(vehicle_id)
    if not vehicle:
        raise HTTPException(status_code=404, detail="vehicle not found")
    # Intentional BOLA: no ownership check.
    return {
        "vehicle_id": vehicle_id,
        "route_history": ["07:22 city-center", "09:10 ring-road", "11:03 charging hub"],
        "acceleration": [1.2, 2.4, 0.8, 2.9],
        "fleet_mode": True,
        "diag_note": "cross-fleet diagnostics temporarily enabled",
        "driver_token": vehicle["driver_token"],
    }
