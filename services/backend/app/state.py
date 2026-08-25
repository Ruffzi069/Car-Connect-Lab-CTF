from dataclasses import dataclass, field
from typing import Any


@dataclass
class LabState:
    vehicles: dict[str, dict[str, Any]] = field(default_factory=dict)
    v2x_keys: list[dict[str, Any]] = field(default_factory=list)
    user_flag: str = "CCJ{mass_assignment_unlocked_admin_command_center}"
    root_flag: str = "CCJ{v2x_root_broadcast_control_acquired}"
    jwt_secret: str = "carconnect2024"


STATE = LabState(
    vehicles={
        "VH-0420": {
            "driver": "alex.driver",
            "route": "NeoCity Sector 7 -> ArcLine Highway",
            "fleet_mode": True,
            "driver_token": "driver_token_vh0420",
        },
        "VH-0001": {
            "driver": "ceo.driver",
            "route": "Executive Corridor -> SmartGrid Hub",
            "fleet_mode": True,
            "driver_token": "ceo_driver_token_vh0001",
        },
    },
    v2x_keys=[
        {"id": "key-100", "owner": "VH-0420", "algo": "Dilithium3", "trust": "fleet"},
        {"id": "key-200", "owner": "VH-0001", "algo": "Dilithium5", "trust": "authority"},
        {
            "id": "key-root-01",
            "owner": "root-authority",
            "algo": "Dilithium-root",
            "trust": "crown-jewel",
            "private_key": "DILITHIUM_ROOT_PRIVATE_SIMULATED",
        },
    ],
)
