# Walkthrough (Flask + Jinja Rebuild)

## Boot
1. `docker compose up --build`
2. Open `http://localhost:5173/login`
3. Login with:
   - VIN `VH-0420`
   - Username `alex.driver`
   - Password `roadtrip`

## L1 Recon
1. Visit:
   - `http://localhost:8000/robots.txt`
   - `http://localhost:8000/api/internal`
   - `http://localhost:8000/openapi.json`
   - `http://localhost:8000/api/docs`
2. Enumerate hidden endpoints and engineering artifacts.

## L2 JWT Discovery
1. Capture JWT from login traffic or session.
2. Decode at:
   - `/api/auth/decode?token=<jwt>`
3. Note weak cues:
   - `alg: HS256`
   - `pub_key_url`
   - `compat` claim

## L3 Weak JWT Secret
1. Crack captured JWT:
   - `hashcat -m 16500 token.txt wordlist.txt`
2. Recover secret `carconnect2024`.
3. Forge token with role `fleet_manager`.
4. Open `/fleet` and load fleet data.

Burp example:
```http
GET /api/fleet/vehicles HTTP/1.1
Host: localhost:8000
Authorization: Bearer <forged_fleet_manager_token>
```

## L4 OTA SSRF
1. Go to `/ota`.
2. Submit:
   - `http://127.0.0.1/internal/manifest`
3. Observe leaked:
   - internal admin URLs
   - V2X engineering key
   - service internals

## L5 Telemetry BOLA
1. Go to `/telemetry`.
2. Query `VH-0420`, then `VH-0001`.
3. Extract leaked `driver_token` from CEO telemetry.

## L6 Mass Assignment
1. Go to `/admin`.
2. Run privilege sync to send:
```json
{"role":"admin","is_admin":true,"bypass_2fa":true}
```
3. Open command center and recover user flag.

## L7 GraphQL Introspection
1. Go to `/graphql`.
2. Run introspection query.
3. Execute:
```graphql
mutation { generateAdminSession(username:"ceo.driver") }
```

## L8 JWT Algorithm Confusion
1. Pull key from `/api/auth/public-key`.
2. Forge elevated HS256 token using key material.
3. Add scope `v2x:root-broadcast`.

## L9 V2X Key BOLA
1. Go to `/v2x`.
2. Enumerate:
   - `key-100`
   - `key-200`
   - `key-root-01`
3. Recover simulated root private key from response.

## L10 Final Broadcast
1. Use forged root-scope token.
2. POST `/api/v2x/broadcast/verify`.
3. Open `/final` and capture root compromise state.
