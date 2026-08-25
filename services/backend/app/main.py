from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routers import admin, auth, devdocs, ota, telemetry, v2x

app = FastAPI(title="CARCONNECT: CROWN JEWELS", version="2.4-dev")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(devdocs.router)
app.include_router(auth.router)
app.include_router(telemetry.router)
app.include_router(ota.router)
app.include_router(admin.router)
app.include_router(v2x.router)


@app.get("/")
def root():
    return {
        "name": "CARCONNECT: CROWN JEWELS",
        "status": "online",
        "ui": "http://localhost:5173",
        "api_docs": "http://localhost:8000/docs",
    }


@app.get("/api/services/status")
def services_status():
    return {
        "gateway": {"status": "online", "version": "2.4-dev"},
        "auth-service": {"status": "online", "mode": "legacy compatibility"},
        "vehicle-service": {"status": "online", "fleet_sync": "enabled"},
        "ota-service": {"status": "online", "validator_mode": "engineering"},
        "graphql-service": {"status": "online", "introspection": "enabled"},
        "v2x-service": {"status": "online", "trust_mode": "mixed"},
        "admin-service": {"status": "online", "command_center": "locked"},
    }


@app.get("/robots.txt")
def robots() -> str:
    return "\n".join(
        [
            "User-agent: *",
            "Allow: /",
            "Disallow: /internal/qa/",
            "Disallow: /admin/command-center",
            "# engineering docs leak: /api/v1/docs",
            "# internal map: /api/internal",
        ]
    )
