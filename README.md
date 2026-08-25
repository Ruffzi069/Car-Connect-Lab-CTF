# CARCONNECT: CROWN JEWELS

Full Flask + Jinja2 automotive cybersecurity range with dockerized microservices and UI-first exploit chain.

## Stack

- Flask services + gateway
- OpenAPI/Swagger exposure at gateway
- Server-rendered frontend (HTML/CSS/JS/Jinja2)
- PostgreSQL seed data
- Docker Compose multi-container lab

## Run

```bash
docker compose up --build
```

## Access

- Infotainment UI: `http://localhost:5173/login`
- Gateway API: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/api/docs`

## Lab Layers

1. OpenAPI exposure and recon
2. JWT claim discovery via UI + logs
3. Weak JWT secret cracking (`carconnect2024`)
4. SSRF through OTA firmware manifest validation
5. BOLA in telemetry vehicle ID access
6. Mass assignment in profile update
7. GraphQL introspection + hidden mutation
8. JWT algorithm confusion flow
9. V2X key BOLA exposure
10. Broadcast forgery and root compromise
