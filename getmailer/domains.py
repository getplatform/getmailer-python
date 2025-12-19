"""Domain operations for the GetMailer SDK."""

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .client import AsyncGetMailer, GetMailer


class Domains:
    """Domain operations."""

    def __init__(self, client: "GetMailer") -> None:
        self.client = client

    def list(self) -> Any:
        """List all domains."""
        return self.client.request("GET", "/api/domains")

    def add(self, name: str) -> Any:
        """
        Add a new domain.

        Args:
            name: Domain name

        Returns:
            Domain response with DNS records
        """
        return self.client.request("POST", "/api/domains", body={"name": name})

    def verify(self, domain_id: str) -> Any:
        """
        Verify a domain.

        Args:
            domain_id: Domain ID

        Returns:
            Domain verification response
        """
        return self.client.request("POST", "/api/domains/verify", body={"domainId": domain_id})

    def delete(self, domain_id: str) -> Any:
        """
        Delete a domain.

        Args:
            domain_id: Domain ID

        Returns:
            Success response
        """
        return self.client.request("DELETE", "/api/domains", query={"id": domain_id})


class AsyncDomains:
    """Async domain operations."""

    def __init__(self, client: "AsyncGetMailer") -> None:
        self.client = client

    async def list(self) -> Any:
        """List all domains (async)."""
        return await self.client.request("GET", "/api/domains")

    async def add(self, name: str) -> Any:
        """Add a new domain (async)."""
        return await self.client.request("POST", "/api/domains", body={"name": name})

    async def verify(self, domain_id: str) -> Any:
        """Verify a domain (async)."""
        return await self.client.request("POST", "/api/domains/verify", body={"domainId": domain_id})

    async def delete(self, domain_id: str) -> Any:
        """Delete a domain (async)."""
        return await self.client.request("DELETE", "/api/domains", query={"id": domain_id})
