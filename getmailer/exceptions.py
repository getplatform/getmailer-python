"""Custom exceptions for the GetMailer SDK."""

from typing import Any, Dict, Optional


class GetMailerError(Exception):
    """Base error class for all GetMailer SDK errors."""

    def __init__(
        self,
        message: str,
        status: Optional[int] = None,
        code: Optional[str] = None,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.details = details

    def __str__(self) -> str:
        if self.status:
            return f"[{self.status}] {self.message}"
        return self.message


class AuthenticationError(GetMailerError):
    """Authentication error (401)."""

    def __init__(self, message: str = "Authentication failed. Please check your API key.", details: Optional[Any] = None) -> None:
        super().__init__(message, status=401, code="AUTHENTICATION_ERROR", details=details)


class RateLimitError(GetMailerError):
    """Rate limit error (429)."""

    def __init__(
        self,
        message: str = "Rate limit exceeded. Please try again later.",
        retry_after: Optional[int] = None,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(message, status=429, code="RATE_LIMIT_ERROR", details=details)
        self.retry_after = retry_after


class ValidationError(GetMailerError):
    """Validation error (400)."""

    def __init__(self, message: str, details: Optional[Any] = None) -> None:
        super().__init__(message, status=400, code="VALIDATION_ERROR", details=details)


class NotFoundError(GetMailerError):
    """Not found error (404)."""

    def __init__(self, message: str, details: Optional[Any] = None) -> None:
        super().__init__(message, status=404, code="NOT_FOUND", details=details)


class ServerError(GetMailerError):
    """Server error (5xx)."""

    def __init__(
        self,
        message: str = "An unexpected server error occurred.",
        status: int = 500,
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(message, status=status, code="SERVER_ERROR", details=details)


class NetworkError(GetMailerError):
    """Network error."""

    def __init__(
        self,
        message: str = "Network error occurred. Please check your connection.",
        details: Optional[Any] = None,
    ) -> None:
        super().__init__(message, code="NETWORK_ERROR", details=details)
