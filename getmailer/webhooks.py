"""Webhook operations for the GetMailer SDK."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

if TYPE_CHECKING:
    from .client import AsyncGetMailer, GetMailer


# Auto-generated from @getmailer/constants - DO NOT EDIT MANUALLY
WEBHOOK_EMAIL_EVENTS = [
    "SENT",
    "DELIVERED",
    "OPENED",
    "CLICKED",
    "BOUNCED",
    "COMPLAINED",
    "FAILED",
]

WEBHOOK_AUTOMATION_EVENTS = [
    "sequence.enrolled",
    "sequence.completed",
    "sequence.exited",
    "sequence.step.sent",
    "sequence.step.skipped",
    "sequence.paused",
    "sequence.resumed",
    "trigger.fired",
]

# Combined list of all webhook events
WEBHOOK_EVENTS = WEBHOOK_EMAIL_EVENTS + WEBHOOK_AUTOMATION_EVENTS


class Webhooks:
    """Webhook operations."""

    def __init__(self, client: "GetMailer") -> None:
        self.client = client

    def get_event_types(self) -> Dict[str, List[str]]:
        """
        Get available webhook event types from the API.

        Returns dict with 'email', 'automation', and 'all' event lists.
        Source of truth for valid webhook events.
        """
        return self.client.request("GET", "/api/webhook-events")

    def list(self) -> Any:
        """List all webhooks."""
        return self.client.request("GET", "/api/webhooks")

    def create(self, name: str, url: str, events: Optional[List[str]] = None) -> Any:
        """Create a new webhook."""
        body: Dict[str, Any] = {"name": name, "url": url}
        if events:
            body["events"] = events
        return self.client.request("POST", "/api/webhooks", body=body)

    def update(
        self, id: str, name: Optional[str] = None, url: Optional[str] = None,
        events: Optional[List[str]] = None, enabled: Optional[bool] = None
    ) -> Any:
        """Update an existing webhook."""
        body: Dict[str, Any] = {"id": id}
        if name:
            body["name"] = name
        if url:
            body["url"] = url
        if events:
            body["events"] = events
        if enabled is not None:
            body["enabled"] = enabled
        return self.client.request("PUT", "/api/webhooks", body=body)

    def delete(self, webhook_id: str) -> Any:
        """Delete a webhook."""
        return self.client.request("DELETE", "/api/webhooks", query={"id": webhook_id})


class AsyncWebhooks:
    """Async webhook operations."""

    def __init__(self, client: "AsyncGetMailer") -> None:
        self.client = client

    async def get_event_types(self) -> Dict[str, List[str]]:
        """
        Get available webhook event types from the API (async).

        Returns dict with 'email', 'automation', and 'all' event lists.
        Source of truth for valid webhook events.
        """
        return await self.client.request("GET", "/api/webhook-events")

    async def list(self) -> Any:
        """List all webhooks (async)."""
        return await self.client.request("GET", "/api/webhooks")

    async def create(self, name: str, url: str, events: Optional[List[str]] = None) -> Any:
        """Create a new webhook (async)."""
        body: Dict[str, Any] = {"name": name, "url": url}
        if events:
            body["events"] = events
        return await self.client.request("POST", "/api/webhooks", body=body)

    async def update(
        self, id: str, name: Optional[str] = None, url: Optional[str] = None,
        events: Optional[List[str]] = None, enabled: Optional[bool] = None
    ) -> Any:
        """Update an existing webhook (async)."""
        body: Dict[str, Any] = {"id": id}
        if name:
            body["name"] = name
        if url:
            body["url"] = url
        if events:
            body["events"] = events
        if enabled is not None:
            body["enabled"] = enabled
        return await self.client.request("PUT", "/api/webhooks", body=body)

    async def delete(self, webhook_id: str) -> Any:
        """Delete a webhook (async)."""
        return await self.client.request("DELETE", "/api/webhooks", query={"id": webhook_id})
