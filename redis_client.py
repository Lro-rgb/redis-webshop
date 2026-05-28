import os
import socket

import redis


DEFAULT_PORTS = (6379, 6380)


def _is_port_open(host: str, port: int, timeout: float = 0.2) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        return sock.connect_ex((host, port)) == 0


def resolve_redis_host() -> str:
    return os.getenv("REDIS_HOST", "localhost")


def resolve_redis_port(host: str | None = None) -> int:
    host = host or resolve_redis_host()
    env_port = os.getenv("REDIS_PORT")

    if env_port:
        return int(env_port)

    for port in DEFAULT_PORTS:
        if _is_port_open(host, port):
            return port

    return DEFAULT_PORTS[0]


def create_redis_client() -> redis.Redis:
    host = resolve_redis_host()
    port = resolve_redis_port(host)
    return redis.Redis(host=host, port=port, decode_responses=True)
