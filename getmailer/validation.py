"""Email validation operations for the GetMailer SDK."""

from typing import TYPE_CHECKING, Any, List

if TYPE_CHECKING:
    from .client import AsyncGetMailer, GetMailer


class Validation:
    """Email validation operations."""

    def __init__(self, client: "GetMailer") -> None:
        self.client = client

    def verify(self, email: str) -> Any:
        """
        Validate a single email address.

        Args:
            email: Email address to validate

        Returns:
            Validation response with details
        """
        return self.client.request("POST", "/api/validation", body={"email": email})

    def verify_batch(self, emails: List[str]) -> Any:
        """
        Validate multiple email addresses.

        Args:
            emails: List of email addresses to validate

        Returns:
            Batch validation response
        """
        return self.client.request("POST", "/api/validation/batch", body={"emails": emails})


class AsyncValidation:
    """Async email validation operations."""

    def __init__(self, client: "AsyncGetMailer") -> None:
        self.client = client

    async def verify(self, email: str) -> Any:
        """Validate a single email address (async)."""
        return await self.client.request("POST", "/api/validation", body={"email": email})

    async def verify_batch(self, emails: List[str]) -> Any:
        """Validate multiple email addresses (async)."""
        return await self.client.request("POST", "/api/validation/batch", body={"emails": emails})
