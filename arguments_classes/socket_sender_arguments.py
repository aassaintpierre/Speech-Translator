from dataclasses import dataclass


@dataclass
class SocketSenderArguments:
    """Arguments for socket sender"""
    send_host: str = "localhost"
    send_port: int = 8001

