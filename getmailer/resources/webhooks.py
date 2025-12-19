"""Webhook resource."""

from typing import TYPE_CHECKING, List, Optional

from getmailer.models import Webhook, WebhookEvent

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class WebhooksResource:
    """
    Webhook management for event notifications.

    Example:
        webhook = client.webhooks.create(
            url="https://myapp.com/webhooks/email",
            events=[WebhookEvent.DELIVERED, WebhookEvent.BOUNCED]
        )
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def create(
        self,
        url: str,
        events: List[WebhookEvent],
    ) -> Webhook:
        """
        Create a new webhook.

        Args:
            url: Webhook endpoint URL
            events: List of events to subscribe to

        Returns:
            Webhook object with secret for verification
        """
        payload = {
            "url": url,
            "events": [e.value if isinstance(e, WebhookEvent) else e for e in events],
        }
        response = self._client._request("POST", "/api/webhooks", json=payload)
        return Webhook.model_validate(response.get("webhook", response))

    def get(self, webhook_id: str) -> Webhook:
        """
        Get webhook by ID.

        Args:
            webhook_id: Webhook ID

        Returns:
            Webhook object
        """
        response = self._client._request("GET", f"/api/webhooks/{webhook_id}")
        return Webhook.model_validate(response.get("webhook", response))

    def list(self) -> List[Webhook]:
        """
        List all webhooks.

        Returns:
            List of Webhook objects
        """
        response = self._client._request("GET", "/api/webhooks")
        return [Webhook.model_validate(w) for w in response.get("webhooks", [])]

    def update(
        self,
        webhook_id: str,
        url: Optional[str] = None,
        events: Optional[List[WebhookEvent]] = None,
        active: Optional[bool] = None,
    ) -> Webhook:
        """
        Update a webhook.

        Args:
            webhook_id: Webhook ID
            url: New URL
            events: New events list
            active: Enable/disable webhook

        Returns:
            Updated Webhook object
        """
        payload = {"id": webhook_id}
        if url is not None:
            payload["url"] = url
        if events is not None:
            payload["events"] = [
                e.value if isinstance(e, WebhookEvent) else e for e in events
            ]
        if active is not None:
            payload["active"] = active

        response = self._client._request("PUT", "/api/webhooks", json=payload)
        return Webhook.model_validate(response.get("webhook", response))

    def delete(self, webhook_id: str) -> bool:
        """
        Delete a webhook.

        Args:
            webhook_id: Webhook ID

        Returns:
            True if deleted successfully
        """
        response = self._client._request("DELETE", f"/api/webhooks?id={webhook_id}")
        return response.get("success", False)

    def test(self, webhook_id: str) -> dict:
        """
        Send a test event to a webhook.

        Args:
            webhook_id: Webhook ID

        Returns:
            Test result
        """
        return self._client._request("POST", f"/api/webhooks/{webhook_id}/test")
