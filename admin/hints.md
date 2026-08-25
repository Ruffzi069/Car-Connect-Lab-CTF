# Progressive Hints (UI + API)

## Layer 1 - Recon
- Easy: login and dashboard mention engineering build artifacts.
- Medium: read `robots.txt` and inspect gateway internal map.
- Strong: use `/openapi.json` and `/api/docs` for endpoint discovery.

## Layer 2 - JWT Discovery
- Easy: token is issued right after vehicle sync.
- Medium: decode token and inspect `alg`, `pub_key_url`, `role`.
- Strong: use `/api/auth/decode` helper endpoint.

## Layer 3 - Weak Secret
- Easy: fleet endpoint hints legacy HS256 compatibility.
- Medium: crack the token signature secret.
- Strong: forge `role=fleet_manager`.

## Layer 4 - OTA SSRF
- Easy: OTA validator fetches URL on server side.
- Medium: try local/internal hosts in `firmware_url`.
- Strong: `127.0.0.1` and `localhost` leak internal diagnostics.

## Layer 5 - Telemetry BOLA
- Easy: telemetry form accepts free vehicle IDs.
- Medium: IDs are enumerable (`VH-0420`, `VH-0001`).
- Strong: CEO record leaks privileged token data.

## Layer 6 - Mass Assignment
- Easy: profile updater accepts broad JSON payload.
- Medium: set hidden booleans directly.
- Strong: send `is_admin=true`, `role=admin`, `bypass_2fa=true`.

## Layer 7 - GraphQL
- Easy: engineering explorer allows custom query.
- Medium: introspection reveals mutation surface.
- Strong: run mutation that generates admin session token.

## Layer 8 - Algorithm Confusion
- Easy: token references public key URL.
- Medium: mixed verifier accepts HS256 and RS256.
- Strong: forge HS256 token using key material.

## Layer 9 - V2X Key BOLA
- Easy: V2X key lookup uses key IDs.
- Medium: ownership check is not enforced.
- Strong: enumerate `key-root-01`.

## Layer 10 - Broadcast Forgery
- Easy: broadcast verifier checks only scope value.
- Medium: craft token with `v2x:root-broadcast`.
- Strong: submit forged token to trigger compromise + root flag.
