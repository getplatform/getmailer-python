"""Error classes for GetMailer SDK."""

from typing import Any, Dict, Optional


class GetMailerError(Exception):
    """Base exception for all GetMailer errors."""

    def __init__(
        self,
        message: str,
        status_code: int = 0,
        code: Optional[str] = None,
        details: Optional[Any] = None,
    ):
        super().__init__(message)
        self.message = message
        self.status_code = status_code
        self.code = code
        self.details = details

    def __str__(self) -> str:
        parts = [self.message]
        if self.code:
            parts.append(f"(code: {self.code})")
        if self.status_code:
            parts.append(f"[HTTP {self.status_code}]")
        return " ".join(parts)


class APIError(GetMailerError):
    """Error returned by the GetMailer API."""

    pass


class AuthenticationError(GetMailerError):
    """Authentication failed - invalid or missing API key."""

    def __init__(
        self,
        message: str = "Invalid or missing API key",
        details: Optional[Any] = None,
    ):
        super().__init__(
            message=message,
            status_code=401,
            code="AUTHENTICATION_ERROR",
            details=details,
        )


class RateLimitError(GetMailerError):
    """Rate limit exceeded."""

    def __init__(
        self,
        message: str = "Rate limit exceeded",
        retry_after: Optional[int] = None,
        details: Optional[Any] = None,
    ):
        super().__init__(
            message=message,
            status_code=429,
            code="RATE_LIMIT_EXCEEDED",
            details=details,
        )
        self.retry_after = retry_after


class ValidationError(GetMailerError):
    """Request validation failed."""

    def __init__(
        self,
        message: str,
        field: Optional[str] = None,
        details: Optional[Any] = None,
    ):
        super().__init__(
            message=message,
            status_code=400,
            code="VALIDATION_ERROR",
            details=details,
        )
        self.field = field


class NotFoundError(GetMailerError):
    """Resource not found."""

    def __init__(
        self,
        message: str = "Resource not found",
        resource_type: Optional[str] = None,
        resource_id: Optional[str] = None,
    ):
        super().__init__(
            message=message,
            status_code=404,
            code="NOT_FOUND",
        )
        self.resource_type = resource_type
        self.resource_id = resource_id


class WebhookSignatureError(GetMailerError):
    """Invalid webhook signature."""

    def __init__(self, message: str = "Invalid webhook signature"):
        super().__init__(
            message=message,
            status_code=400,
            code="INVALID_SIGNATURE",
        )


def raise_for_status(response_data: Dict[str, Any], status_code: int) -> None:
    """Raise an appropriate exception based on the API response."""
    if status_code < 400:
        return

    error_message = response_data.get("error", "Unknown error")
    error_code = response_data.get("code")
    details = response_data.get("details")

    if status_code == 401:
        raise AuthenticationError(message=error_message, details=details)
    elif status_code == 429:
        retry_after = response_data.get("retryAfter")
        raise RateLimitError(
            message=error_message, retry_after=retry_after, details=details
        )
    elif status_code == 404:
        raise NotFoundError(message=error_message)
    elif status_code == 400:
        field = response_data.get("field")
        raise ValidationError(message=error_message, field=field, details=details)
    else:
        raise APIError(
            message=error_message,
            status_code=status_code,
            code=error_code,
            details=details,
        )
