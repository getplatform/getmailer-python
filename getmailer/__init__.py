"""GetMailer Python SDK."""

from .client import AsyncGetMailer, GetMailer
from .exceptions import (
    AuthenticationError,
    GetMailerError,
    NetworkError,
    NotFoundError,
    RateLimitError,
    ServerError,
    ValidationError,
)

__version__ = "0.1.0"

__all__ = [
    "GetMailer",
    "AsyncGetMailer",
    "GetMailerError",
    "AuthenticationError",
    "ValidationError",
    "RateLimitError",
    "NotFoundError",
    "ServerError",
    "NetworkError",
]
