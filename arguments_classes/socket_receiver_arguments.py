from dataclasses import dataclass


@dataclass
class SocketReceiverArguments:
    """Arguments for socket receiver"""
    recv_host: str = "localhost"
    recv_port: int = 8000
    chunk_size: int = 1024

