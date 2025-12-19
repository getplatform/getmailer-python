"""Audience resource."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

from getmailer.models import Audience, Contact

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class AudiencesResource:
    """
    Audience and contact management.

    Example:
        # Create an audience
        audience = client.audiences.create(name="Newsletter Subscribers")

        # Add contacts
        client.audiences.add_contacts(
            audience.id,
            contacts=[
                {"email": "user@example.com", "firstName": "John"}
            ]
        )
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def create(
        self,
        name: str,
        description: Optional[str] = None,
    ) -> Audience:
        """
        Create a new audience.

        Args:
            name: Audience name
            description: Audience description

        Returns:
            Audience object
        """
        payload = {"name": name}
        if description:
            payload["description"] = description

        response = self._client._request("POST", "/api/audiences", json=payload)
        return Audience.model_validate(response.get("audience", response))

    def get(self, audience_id: str) -> Audience:
        """
        Get audience by ID.

        Args:
            audience_id: Audience ID

        Returns:
            Audience object
        """
        response = self._client._request("GET", f"/api/audiences/{audience_id}")
        return Audience.model_validate(response.get("audience", response))

    def list(self) -> List[Audience]:
        """
        List all audiences.

        Returns:
            List of Audience objects
        """
        response = self._client._request("GET", "/api/audiences")
        return [Audience.model_validate(a) for a in response.get("audiences", [])]

    def update(
        self,
        audience_id: str,
        name: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Audience:
        """
        Update an audience.

        Args:
            audience_id: Audience ID
            name: New name
            description: New description

        Returns:
            Updated Audience object
        """
        payload = {"id": audience_id}
        if name is not None:
            payload["name"] = name
        if description is not None:
            payload["description"] = description

        response = self._client._request("PUT", "/api/audiences", json=payload)
        return Audience.model_validate(response.get("audience", response))

    def delete(self, audience_id: str) -> bool:
        """
        Delete an audience.

        Args:
            audience_id: Audience ID

        Returns:
            True if deleted successfully
        """
        response = self._client._request("DELETE", f"/api/audiences?id={audience_id}")
        return response.get("success", False)

    def add_contacts(
        self,
        audience_id: str,
        contacts: List[Dict[str, Any]],
    ) -> Dict[str, Any]:
        """
        Add contacts to an audience.

        Args:
            audience_id: Audience ID
            contacts: List of contact dicts with email, firstName, lastName, etc.

        Returns:
            Dict with added count and any errors
        """
        return self._client._request(
            "POST",
            f"/api/audiences/{audience_id}/contacts",
            json={"contacts": contacts},
        )

    def get_contacts(
        self,
        audience_id: str,
        cursor: Optional[str] = None,
        limit: int = 50,
        subscribed: Optional[bool] = None,
    ) -> Dict[str, Any]:
        """
        Get contacts in an audience.

        Args:
            audience_id: Audience ID
            cursor: Pagination cursor
            limit: Number of contacts to return
            subscribed: Filter by subscription status

        Returns:
            Dict with contacts list and nextCursor
        """
        params: Dict[str, Any] = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        if subscribed is not None:
            params["subscribed"] = subscribed

        response = self._client._request(
            "GET", f"/api/audiences/{audience_id}/contacts", params=params
        )
        return {
            "contacts": [Contact.model_validate(c) for c in response.get("contacts", [])],
            "next_cursor": response.get("nextCursor"),
        }

    def update_contact(
        self,
        audience_id: str,
        email: str,
        **fields: Any,
    ) -> Contact:
        """
        Update a contact.

        Args:
            audience_id: Audience ID
            email: Contact email
            **fields: Fields to update (firstName, lastName, customFields, etc.)

        Returns:
            Updated Contact object
        """
        payload = {"email": email, **fields}
        response = self._client._request(
            "PUT",
            f"/api/audiences/{audience_id}/contacts",
            json=payload,
        )
        return Contact.model_validate(response.get("contact", response))

    def remove_contact(self, audience_id: str, email: str) -> bool:
        """
        Remove a contact from an audience.

        Args:
            audience_id: Audience ID
            email: Contact email

        Returns:
            True if removed successfully
        """
        response = self._client._request(
            "DELETE",
            f"/api/audiences/{audience_id}/contacts",
            json={"email": email},
        )
        return response.get("success", False)
