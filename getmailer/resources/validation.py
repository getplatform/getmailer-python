"""Email validation resource."""

from typing import TYPE_CHECKING, Any, Dict, List

from getmailer.models import ValidationResult

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class ValidationResource:
    """
    Email validation and list hygiene.

    Example:
        # Validate a single email
        result = client.validation.validate("user@example.com")
        if result.valid:
            print(f"Email is valid with score {result.score}")

        # Validate multiple emails
        results = client.validation.validate_batch([
            "user1@example.com",
            "user2@example.com"
        ])
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def validate(self, email: str) -> ValidationResult:
        """
        Validate a single email address.

        Args:
            email: Email address to validate

        Returns:
            ValidationResult with score, validity, and details
        """
        response = self._client._request(
            "POST", "/api/validate", json={"email": email}
        )
        return ValidationResult.model_validate(response)

    def validate_batch(self, emails: List[str]) -> Dict[str, Any]:
        """
        Validate multiple email addresses.

        Args:
            emails: List of email addresses

        Returns:
            Dict with results list and summary
        """
        response = self._client._request(
            "POST", "/api/validate", json={"emails": emails}
        )
        return {
            "results": [ValidationResult.model_validate(r) for r in response.get("results", [])],
            "summary": response.get("summary", {}),
        }

    def analyze_list(self, audience_id: str) -> Dict[str, Any]:
        """
        Analyze the health of an audience list.

        Args:
            audience_id: Audience ID

        Returns:
            Dict with list health analysis
        """
        return self._client._request(
            "GET", f"/api/validation/analyze/{audience_id}"
        )
