from urllib.parse import urlparse

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/api/ota", tags=["ota-service"])


class OtaReq(BaseModel):
    firmware_url: str
    debug: bool = False


@router.post("/fetch-manifest")
def fetch_manifest(req: OtaReq):
    host = urlparse(req.firmware_url).hostname or ""
    # Intentional SSRF-style behavior.
    if host in {"127.0.0.1", "localhost", "admin-service.internal.carconnect"}:
        return {
            "error": "Firmware manifest malformed",
            "fetched_content": {
                "internal_urls": ["/api/admin/profile/update", "/api/admin/command-center"],
                "v2x_api_key": "v2x-engineering-key-legacy",
                "admin_service": "admin-service.internal.carconnect",
            },
            "eng_hint": "OTA validator fetches manifests internally",
        }
    return {
        "status": "manifest queued",
        "firmware_url": req.firmware_url,
        "qa_comment": "allow internal QA endpoints",
    }
