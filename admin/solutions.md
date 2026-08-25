# Solutions Reference (Flask Rebuild)

## Secrets
- JWT weak secret: `carconnect2024`
- V2X engineering key: `v2x-engineering-key-legacy`

## User Flag
- Layer: 6 (mass assignment)
- Endpoint: `/api/admin/command-center`
- Value: `CCJ{mass_assignment_unlocked_admin_command_center}`

## Root Flag
- Layer: 10 (broadcast forgery)
- Endpoint: `/api/v2x/broadcast/verify`
- Value: `CCJ{v2x_root_broadcast_control_acquired}`

## Notes
- `generateAdminSession` is exposed in GraphQL mutation surface.
- V2X key lookup leaks root key due to disabled ownership validation.
