from urllib.parse import urlparse

from flask import Flask, jsonify, request

app = Flask(__name__)


@app.post("/fetch-manifest")
def fetch_manifest():
    body = request.get_json(force=True)
    firmware_url = body.get("firmware_url", "")
    host = urlparse(firmware_url).hostname or ""
    if host in {"127.0.0.1", "localhost", "admin-service.internal.carconnect"}:
        return jsonify(
            {
                "error": "Firmware manifest malformed",
                "fetched_content": {
                    "internal_urls": ["/api/admin/profile/update", "/api/admin/command-center"],
                    "v2x_api_key": "v2x-engineering-key-legacy",
                    "admin_service": "admin-service.internal.carconnect",
                },
                "trace": "Response body returned from admin-service",
            }
        )
    return jsonify({"status": "manifest queued", "firmware_url": firmware_url})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5003, debug=True)
