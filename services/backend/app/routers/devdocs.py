from fastapi import APIRouter

router = APIRouter(tags=["gateway"])


@router.get("/api/internal")
def internal_map():
    return {
        "gateway": "gw.carconnect.local",
        "auth_service": "auth.internal.carconnect",
        "ota_service": "ota-validator.internal.carconnect",
        "v2x_service": "v2x-trust.internal.carconnect",
        "warning": "version mismatch warning: ota-service=2.5, gateway=2.4-dev",
    }


@router.get("/api/v1/docs")
def exposed_docs():
    return {
        "notice": "engineering build: debug=true available for diagnostics",
        "services": [
            "/api/services/status",
            "/api/auth/login",
            "/api/auth/public-key",
            "/api/fleet/vehicles",
            "/api/admin/profile",
            "/api/admin/profile/update",
            "/api/admin/command-center",
            "/api/ota/fetch-manifest",
            "/api/telemetry/{vehicle_id}",
            "/graphql",
            "/api/v2x/keys/{key_id}",
            "/api/v2x/broadcast/verify",
        ],
        "hidden_params": {"debug": "true", "compat_mode": "legacy"},
    }
