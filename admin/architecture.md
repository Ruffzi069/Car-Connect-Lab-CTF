# CARCONNECT Architecture (Flask Rebuild)

## Service Topology

- `frontend` (Flask + Jinja2): immersive infotainment pages and interaction workflows
- `gateway` (Flask): central API facade, internal map, OpenAPI/Swagger exposure, service proxy
- `auth-service`: login, JWT issuance, public key endpoint, decode helper
- `vehicle-service`: fleet listing and telemetry data access
- `ota-service`: firmware manifest validator with server-side URL fetch logic
- `admin-service`: profile and command center endpoints with mass assignment flaw
- `graphql-service`: GraphQL schema and privileged mutation
- `v2x-service`: V2X key management and broadcast verification
- `postgres`: seeded fleet + key + flags data tables

## UI Surfaces

- `/login`: vehicle sync and auth entrypoint
- `/dashboard`: primary infotainment view with health and architecture breadcrumbs
- `/fleet`: fleet escalation and role-based visibility
- `/ota`: firmware validator and SSRF trace surface
- `/telemetry`: vehicle ID driven telemetry (BOLA)
- `/driver`: profile and identity context
- `/admin`: privilege escalation and SOC-like command center
- `/graphql`: engineering API explorer
- `/v2x`: trust graph, key hierarchy, broadcast controls
- `/final`: final compromise visualization

## Security Learning Path

- L1 recon through `/robots.txt`, `/api/internal`, `/openapi.json`, `/api/docs`
- L2 JWT claim discovery from issued token + UI debug cues
- L3 HS256 weak secret abuse to forge `fleet_manager`
- L4 OTA SSRF on `firmware_url` with leaked internal metadata
- L5 Telemetry BOLA by swapping vehicle ID values
- L6 Mass assignment on admin profile updater
- L7 GraphQL introspection + hidden mutation abuse
- L8 Mixed algorithm verification weakness in V2X token path
- L9 Key ID BOLA exposing root key material
- L10 Root broadcast scope forgery and final override
