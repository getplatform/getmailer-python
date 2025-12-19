"""Template resource."""

from typing import TYPE_CHECKING, List, Optional

from getmailer.models import Template

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class TemplatesResource:
    """
    Email template management.

    Example:
        # Create a template
        template = client.templates.create(
            name="Welcome",
            subject="Welcome, {{name}}!",
            html="<h1>Hello {{name}}</h1>"
        )

        # Use template in email
        client.emails.send(
            from_email="hello@example.com",
            to=["user@example.com"],
            template_id=template.id,
            variables={"name": "John"}
        )
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def create(
        self,
        name: str,
        subject: str,
        html: str,
        text: Optional[str] = None,
    ) -> Template:
        """
        Create a new template.

        Args:
            name: Template name
            subject: Subject line (can contain {{variables}})
            html: HTML body (can contain {{variables}})
            text: Plain text body (optional)

        Returns:
            Template object
        """
        payload = {
            "name": name,
            "subject": subject,
            "html": html,
        }
        if text:
            payload["text"] = text

        response = self._client._request("POST", "/api/templates", json=payload)
        return Template.model_validate(response.get("template", response))

    def get(self, template_id: str) -> Template:
        """
        Get template by ID.

        Args:
            template_id: Template ID

        Returns:
            Template object
        """
        response = self._client._request("GET", f"/api/templates/{template_id}")
        return Template.model_validate(response.get("template", response))

    def list(self) -> List[Template]:
        """
        List all templates.

        Returns:
            List of Template objects
        """
        response = self._client._request("GET", "/api/templates")
        return [Template.model_validate(t) for t in response.get("templates", [])]

    def update(
        self,
        template_id: str,
        name: Optional[str] = None,
        subject: Optional[str] = None,
        html: Optional[str] = None,
        text: Optional[str] = None,
    ) -> Template:
        """
        Update a template.

        Args:
            template_id: Template ID
            name: New name
            subject: New subject
            html: New HTML body
            text: New plain text body

        Returns:
            Updated Template object
        """
        payload = {"id": template_id}
        if name is not None:
            payload["name"] = name
        if subject is not None:
            payload["subject"] = subject
        if html is not None:
            payload["html"] = html
        if text is not None:
            payload["text"] = text

        response = self._client._request("PUT", "/api/templates", json=payload)
        return Template.model_validate(response.get("template", response))

    def delete(self, template_id: str) -> bool:
        """
        Delete a template.

        Args:
            template_id: Template ID

        Returns:
            True if deleted successfully
        """
        response = self._client._request("DELETE", f"/api/templates?id={template_id}")
        return response.get("success", False)

    def render(
        self,
        template_id: str,
        variables: dict,
    ) -> dict:
        """
        Render a template with variables (preview).

        Args:
            template_id: Template ID
            variables: Template variables

        Returns:
            Dict with rendered subject, html, and text
        """
        return self._client._request(
            "POST",
            f"/api/templates/{template_id}/render",
            json={"variables": variables},
        )
