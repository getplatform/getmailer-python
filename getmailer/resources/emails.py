"""Email resource."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

from getmailer.models import Email, EmailEvent

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class EmailsResource:
    """
    Email sending and management.

    Example:
        # Send an email
        email = client.emails.send(
            from_email="hello@yourdomain.com",
            to=["user@example.com"],
            subject="Hello",
            html="<h1>Hello World!</h1>"
        )

        # Send with template
        email = client.emails.send(
            from_email="hello@yourdomain.com",
            to=["user@example.com"],
            template_id="tmpl_xxx",
            variables={"name": "John"}
        )
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def send(
        self,
        from_email: str,
        to: List[str],
        subject: Optional[str] = None,
        html: Optional[str] = None,
        text: Optional[str] = None,
        cc: Optional[List[str]] = None,
        bcc: Optional[List[str]] = None,
        reply_to: Optional[str] = None,
        template_id: Optional[str] = None,
        variables: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        attachments: Optional[List[Dict[str, Any]]] = None,
        tags: Optional[List[str]] = None,
    ) -> Email:
        """
        Send an email.

        Args:
            from_email: Sender email address
            to: List of recipient email addresses
            subject: Email subject (required if not using template)
            html: HTML body
            text: Plain text body
            cc: CC recipients
            bcc: BCC recipients
            reply_to: Reply-to address
            template_id: Template ID to use
            variables: Template variables
            headers: Custom email headers
            attachments: File attachments
            tags: Tags for categorization

        Returns:
            Email object with id, status, etc.

        Example:
            email = client.emails.send(
                from_email="hello@example.com",
                to=["user@example.com"],
                subject="Welcome!",
                html="<h1>Welcome to our service!</h1>"
            )
            print(f"Email sent: {email.id}")
        """
        payload: Dict[str, Any] = {
            "from": from_email,
            "to": to,
        }

        if subject:
            payload["subject"] = subject
        if html:
            payload["html"] = html
        if text:
            payload["text"] = text
        if cc:
            payload["cc"] = cc
        if bcc:
            payload["bcc"] = bcc
        if reply_to:
            payload["replyTo"] = reply_to
        if template_id:
            payload["templateId"] = template_id
        if variables:
            payload["variables"] = variables
        if headers:
            payload["headers"] = headers
        if attachments:
            payload["attachments"] = attachments
        if tags:
            payload["tags"] = tags

        response = self._client._request("POST", "/api/emails", json=payload)
        return Email.model_validate(response.get("email", response))

    def get(self, email_id: str) -> Email:
        """
        Get email by ID.

        Args:
            email_id: Email ID

        Returns:
            Email object
        """
        response = self._client._request("GET", f"/api/emails/{email_id}")
        return Email.model_validate(response.get("email", response))

    def list(
        self,
        cursor: Optional[str] = None,
        limit: int = 20,
        status: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        List emails.

        Args:
            cursor: Pagination cursor
            limit: Number of emails to return
            status: Filter by status

        Returns:
            Dict with emails list and nextCursor
        """
        params: Dict[str, Any] = {"limit": limit}
        if cursor:
            params["cursor"] = cursor
        if status:
            params["status"] = status

        response = self._client._request("GET", "/api/emails", params=params)
        return {
            "emails": [Email.model_validate(e) for e in response.get("emails", [])],
            "next_cursor": response.get("nextCursor"),
        }

    def get_events(self, email_id: str) -> List[EmailEvent]:
        """
        Get events for an email.

        Args:
            email_id: Email ID

        Returns:
            List of email events
        """
        response = self._client._request("GET", f"/api/emails/{email_id}")
        events = response.get("events", [])
        return [EmailEvent.model_validate(e) for e in events]

    def batch_send(
        self,
        name: str,
        from_email: str,
        recipients: List[Dict[str, Any]],
        subject: Optional[str] = None,
        html: Optional[str] = None,
        text: Optional[str] = None,
        template_id: Optional[str] = None,
        reply_to: Optional[str] = None,
    ) -> Dict[str, Any]:
        """
        Send batch emails.

        Args:
            name: Batch name
            from_email: Sender email
            recipients: List of recipients with optional variables
            subject: Email subject
            html: HTML body
            text: Plain text body
            template_id: Template ID
            reply_to: Reply-to address

        Returns:
            Batch job info

        Example:
            batch = client.emails.batch_send(
                name="Newsletter",
                from_email="newsletter@example.com",
                template_id="tmpl_xxx",
                recipients=[
                    {"to": "user1@example.com", "variables": {"name": "Alice"}},
                    {"to": "user2@example.com", "variables": {"name": "Bob"}},
                ]
            )
        """
        payload: Dict[str, Any] = {
            "name": name,
            "from": from_email,
            "recipients": recipients,
        }

        if subject:
            payload["subject"] = subject
        if html:
            payload["html"] = html
        if text:
            payload["text"] = text
        if template_id:
            payload["templateId"] = template_id
        if reply_to:
            payload["replyTo"] = reply_to

        return self._client._request("POST", "/api/batch", json=payload)
