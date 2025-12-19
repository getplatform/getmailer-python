"""API Keys resource."""

from typing import TYPE_CHECKING, List

from getmailer.models import ApiKey

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class KeysResource:
    """
    API key management.

    Example:
        # Create a new API key
        result = client.keys.create("Production Key")
        print(f"New key: {result['key']}")  # Only shown once!
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def create(self, name: str) -> dict:
        """
        Create a new API key.

        Args:
            name: Key name/description

        Returns:
            Dict with apiKey info and the actual key (only shown once!)
        """
        response = self._client._request("POST", "/api/keys", json={"name": name})
        return {
            "api_key": ApiKey.model_validate(response.get("apiKey", {})),
            "key": response.get("key"),  # Full key, only returned on creation
        }

    def list(self) -> List[ApiKey]:
        """
        List all API keys.

        Returns:
            List of ApiKey objects (with masked keys)
        """
        response = self._client._request("GET", "/api/keys")
        return [ApiKey.model_validate(k) for k in response.get("apiKeys", [])]

    def delete(self, key_id: str) -> bool:
        """
        Delete an API key.

        Args:
            key_id: API key ID

        Returns:
            True if deleted successfully
        """
        response = self._client._request("DELETE", f"/api/keys?id={key_id}")
        return response.get("success", False)
