"""Suppression list resource."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

from getmailer.models import SuppressionEntry, SuppressionReason

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class SuppressionResource:
    """
    Suppression list management.

    Example:
        # Add to suppression list
        client.suppression.add(["bad@example.com"], reason=SuppressionReason.MANUAL)

        # Check if suppressed
        if client.suppression.check("user@example.com"):
            print("Email is suppressed")
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def add(
        self,
        emails: List[str],
        reason: SuppressionReason = SuppressionReason.MANUAL,
    ) -> List[SuppressionEntry]:
        """
        Add emails to suppression list.

        Args:
            emails: List of email addresses
            reason: Suppression reason

        Returns:
            List of created suppression entries
        """
        payload = {
            "emails": emails,
            "reason": reason.value if isinstance(reason, SuppressionReason) else reason,
        }
        response = self._client._request("POST", "/api/suppression", json=payload)
        return [SuppressionEntry.model_validate(e) for e in response.get("entries", [])]

    def remove(self, emails: List[str]) -> bool:
        """
        Remove emails from suppression list.

        Args:
            emails: List of email addresses

        Returns:
            True if removed successfully
        """
        response = self._client._request(
            "DELETE", "/api/suppression", json={"emails": emails}
        )
        return response.get("success", False)

    def check(self, email: str) -> bool:
        """
        Check if an email is suppressed.

        Args:
            email: Email address

        Returns:
            True if email is suppressed
        """
        response = self._client._request(
            "GET", "/api/suppression/check", params={"email": email}
        )
        return response.get("suppressed", False)

    def list(
        self,
        cursor: Optional[str] = None,
        limit: int = 50,
        reason: Optional[SuppressionReason] = None,
    ) -> Dict[str, Any]:
        """
        List suppression entries.

        Args:
            cursor: Pagination cursor
            limit: Number of entries to return
            reason: Filter by reason

        Returns:
            Dict with entries list and nextCursor
        """
        params: Dict[str, Any] = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        if reason:
            params["reason"] = reason.value if isinstance(reason, SuppressionReason) else reason

        response = self._client._request("GET", "/api/suppression", params=params)
        return {
            "entries": [SuppressionEntry.model_validate(e) for e in response.get("entries", [])],
            "next_cursor": response.get("nextCursor"),
        }
