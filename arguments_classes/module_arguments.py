from dataclasses import dataclass
from typing import Optional


@dataclass
class ModuleArguments:
    """Arguments for the main module configuration"""
    mode: str = "local"  # local or socket
    device: str = "cpu"  # cpu, cuda, mps
    log_level: str = "info"  # debug, info, warning, error
    local_mac_optimal_settings: Optional[str] = None