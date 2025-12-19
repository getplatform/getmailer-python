"""Audience operations for the GetMailer SDK."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

if TYPE_CHECKING:
    from .client import AsyncGetMailer, GetMailer


class AudienceContacts:
    """Audience contact operations."""

    def __init__(self, client: "GetMailer", audience_id: str) -> None:
        self.client = client
        self.audience_id = audience_id

    def list(self, subscribed: Optional[bool] = None, search: Optional[str] = None,
             limit: Optional[int] = None, cursor: Optional[str] = None) -> Any:
        """List contacts in the audience."""
        query: Dict[str, Any] = {}
        if subscribed is not None:
            query["subscribed"] = subscribed
        if search:
            query["search"] = search
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor
        return self.client.request("GET", f"/api/audiences/{self.audience_id}/contacts", query=query)

    def add(self, email: str, first_name: Optional[str] = None, last_name: Optional[str] = None,
            custom_fields: Optional[Dict[str, Any]] = None) -> Any:
        """Add a single contact to the audience."""
        contact = {"email": email}
        if first_name:
            contact["firstName"] = first_name
        if last_name:
            contact["lastName"] = last_name
        if custom_fields:
            contact["customFields"] = custom_fields
        return self.client.request("POST", f"/api/audiences/{self.audience_id}/contacts",
                                   body={"contacts": [contact]})

    def add_bulk(self, contacts: List[Dict[str, Any]]) -> Any:
        """Add multiple contacts to the audience (bulk)."""
        return self.client.request("POST", f"/api/audiences/{self.audience_id}/contacts",
                                  body={"contacts": contacts})

    def remove(self, emails: List[str]) -> Any:
        """Remove contacts from the audience."""
        return self.client.request("DELETE", f"/api/audiences/{self.audience_id}/contacts",
                                  body={"emails": emails})


class Audiences:
    """Audience operations."""

    def __init__(self, client: "GetMailer") -> None:
        self.client = client

    def list(self, limit: Optional[int] = None, cursor: Optional[str] = None) -> Any:
        """List all audiences."""
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor
        return self.client.request("GET", "/api/audiences", query=query)

    def get(self, audience_id: str) -> Any:
        """Get a single audience by ID."""
        return self.client.request("GET", f"/api/audiences/{audience_id}")

    def create(self, name: str, description: Optional[str] = None) -> Any:
        """Create a new audience."""
        body: Dict[str, Any] = {"name": name}
        if description:
            body["description"] = description
        return self.client.request("POST", "/api/audiences", body=body)

    def delete(self, audience_id: str) -> Any:
        """Delete an audience."""
        return self.client.request("DELETE", f"/api/audiences/{audience_id}")

    def contacts(self, audience_id: str) -> AudienceContacts:
        """Get contact operations for a specific audience."""
        return AudienceContacts(self.client, audience_id)


class AsyncAudienceContacts:
    """Async audience contact operations."""

    def __init__(self, client: "AsyncGetMailer", audience_id: str) -> None:
        self.client = client
        self.audience_id = audience_id

    async def list(self, subscribed: Optional[bool] = None, search: Optional[str] = None,
                  limit: Optional[int] = None, cursor: Optional[str] = None) -> Any:
        """List contacts in the audience (async)."""
        query: Dict[str, Any] = {}
        if subscribed is not None:
            query["subscribed"] = subscribed
        if search:
            query["search"] = search
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor
        return await self.client.request("GET", f"/api/audiences/{self.audience_id}/contacts", query=query)

    async def add(self, email: str, first_name: Optional[str] = None, last_name: Optional[str] = None,
                 custom_fields: Optional[Dict[str, Any]] = None) -> Any:
        """Add a single contact to the audience (async)."""
        contact = {"email": email}
        if first_name:
            contact["firstName"] = first_name
        if last_name:
            contact["lastName"] = last_name
        if custom_fields:
            contact["customFields"] = custom_fields
        return await self.client.request("POST", f"/api/audiences/{self.audience_id}/contacts",
                                        body={"contacts": [contact]})

    async def add_bulk(self, contacts: List[Dict[str, Any]]) -> Any:
        """Add multiple contacts to the audience (async)."""
        return await self.client.request("POST", f"/api/audiences/{self.audience_id}/contacts",
                                        body={"contacts": contacts})

    async def remove(self, emails: List[str]) -> Any:
        """Remove contacts from the audience (async)."""
        return await self.client.request("DELETE", f"/api/audiences/{self.audience_id}/contacts",
                                        body={"emails": emails})


class AsyncAudiences:
    """Async audience operations."""

    def __init__(self, client: "AsyncGetMailer") -> None:
        self.client = client

    async def list(self, limit: Optional[int] = None, cursor: Optional[str] = None) -> Any:
        """List all audiences (async)."""
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor
        return await self.client.request("GET", "/api/audiences", query=query)

    async def get(self, audience_id: str) -> Any:
        """Get a single audience by ID (async)."""
        return await self.client.request("GET", f"/api/audiences/{audience_id}")

    async def create(self, name: str, description: Optional[str] = None) -> Any:
        """Create a new audience (async)."""
        body: Dict[str, Any] = {"name": name}
        if description:
            body["description"] = description
        return await self.client.request("POST", "/api/audiences", body=body)

    async def delete(self, audience_id: str) -> Any:
        """Delete an audience (async)."""
        return await self.client.request("DELETE", f"/api/audiences/{audience_id}")

    def contacts(self, audience_id: str) -> AsyncAudienceContacts:
        """Get contact operations for a specific audience."""
        return AsyncAudienceContacts(self.client, audience_id)
