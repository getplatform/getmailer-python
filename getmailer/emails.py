"""Email operations for the GetMailer SDK."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional, Union

if TYPE_CHECKING:
    from .client import AsyncGetMailer, GetMailer


def _normalize_recipients(recipients: Union[str, List[str]]) -> List[str]:
    """Normalize recipients to a list."""
    return [recipients] if isinstance(recipients, str) else recipients


class Emails:
    """Email operations."""

    def __init__(self, client: "GetMailer") -> None:
        self.client = client

    def send(
        self,
        from_email: str,
        to: Union[str, List[str]],
        subject: str,
        html: Optional[str] = None,
        text: Optional[str] = None,
        cc: Optional[Union[str, List[str]]] = None,
        bcc: Optional[Union[str, List[str]]] = None,
        reply_to: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        tags: Optional[List[str]] = None,
        scheduled_at: Optional[str] = None,
        test_mode: Optional[bool] = None,
    ) -> Any:
        """
        Send a single email.

        Args:
            from_email: Sender email address
            to: Recipient email address(es)
            subject: Email subject
            html: HTML content
            text: Plain text content
            cc: CC recipients
            bcc: BCC recipients
            reply_to: Reply-To address
            headers: Custom headers
            tags: Tags for categorization
            scheduled_at: Schedule email for later (ISO 8601 date string)
            test_mode: Enable test mode (email won't actually be sent)

        Returns:
            Email response with id, status, etc.
        """
        body: Dict[str, Any] = {
            "from": from_email,
            "to": _normalize_recipients(to),
            "subject": subject,
        }

        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if cc:
            body["cc"] = _normalize_recipients(cc)
        if bcc:
            body["bcc"] = _normalize_recipients(bcc)
        if reply_to:
            body["replyTo"] = reply_to
        if headers:
            body["headers"] = headers
        if tags:
            body["tags"] = tags
        if scheduled_at:
            body["scheduledAt"] = scheduled_at
        if test_mode is not None:
            body["testMode"] = test_mode

        return self.client.request("POST", "/api/emails", body=body)

    def send_template(
        self,
        from_email: str,
        to: Union[str, List[str]],
        template_id: str,
        variables: Optional[Dict[str, str]] = None,
        cc: Optional[Union[str, List[str]]] = None,
        bcc: Optional[Union[str, List[str]]] = None,
        reply_to: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        tags: Optional[List[str]] = None,
        scheduled_at: Optional[str] = None,
        test_mode: Optional[bool] = None,
    ) -> Any:
        """
        Send an email using a template.

        Args:
            from_email: Sender email address
            to: Recipient email address(es)
            template_id: Template ID
            variables: Template variables
            cc: CC recipients
            bcc: BCC recipients
            reply_to: Reply-To address
            headers: Custom headers
            tags: Tags for categorization
            scheduled_at: Schedule email for later (ISO 8601 date string)
            test_mode: Enable test mode (email won't actually be sent)

        Returns:
            Email response with id, status, etc.
        """
        body: Dict[str, Any] = {
            "from": from_email,
            "to": _normalize_recipients(to),
            "templateId": template_id,
        }

        if variables:
            body["variables"] = variables
        if cc:
            body["cc"] = _normalize_recipients(cc)
        if bcc:
            body["bcc"] = _normalize_recipients(bcc)
        if reply_to:
            body["replyTo"] = reply_to
        if headers:
            body["headers"] = headers
        if tags:
            body["tags"] = tags
        if scheduled_at:
            body["scheduledAt"] = scheduled_at
        if test_mode is not None:
            body["testMode"] = test_mode

        return self.client.request("POST", "/api/emails", body=body)

    def send_batch(
        self,
        from_email: str,
        recipients: List[Union[str, Dict[str, Any]]],
        name: Optional[str] = None,
        subject: Optional[str] = None,
        html: Optional[str] = None,
        text: Optional[str] = None,
        template_id: Optional[str] = None,
        reply_to: Optional[str] = None,
    ) -> Any:
        """
        Send batch emails.

        Args:
            from_email: Sender email address
            recipients: List of recipient emails or dicts with 'to' and optional 'variables'
            name: Batch name (optional)
            subject: Email subject (or use template)
            html: HTML content (or use template)
            text: Plain text content (or use template)
            template_id: Template ID (instead of subject/html/text)
            reply_to: Reply-To address

        Returns:
            Batch response with id and status
        """
        body: Dict[str, Any] = {
            "from": from_email,
            "recipients": recipients,
        }

        if name:
            body["name"] = name
        if subject:
            body["subject"] = subject
        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if template_id:
            body["templateId"] = template_id
        if reply_to:
            body["replyTo"] = reply_to

        return self.client.request("POST", "/api/batch", body=body)

    def get(self, email_id: str) -> Any:
        """
        Get a single email by ID.

        Args:
            email_id: Email ID

        Returns:
            Email details
        """
        return self.client.request("GET", f"/api/emails/{email_id}")

    def list(
        self,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> Any:
        """
        List sent emails.

        Args:
            limit: Maximum number of items to return (1-100)
            cursor: Cursor for pagination

        Returns:
            Email list response
        """
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor

        return self.client.request("GET", "/api/emails", query=query)

    def list_batches(
        self,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> Any:
        """
        List batch jobs.

        Args:
            limit: Maximum number of items to return (1-100)
            cursor: Cursor for pagination

        Returns:
            Batch list response
        """
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor

        return self.client.request("GET", "/api/batch", query=query)

    def get_batch(self, batch_id: str) -> Any:
        """
        Get batch details.

        Args:
            batch_id: Batch ID

        Returns:
            Batch details
        """
        return self.client.request("GET", f"/api/batch/{batch_id}")

    def cancel_batch(self, batch_id: str) -> Any:
        """
        Cancel a batch.

        Args:
            batch_id: Batch ID

        Returns:
            Success response
        """
        return self.client.request("DELETE", "/api/batch", query={"id": batch_id})

    def simulate(self, email_id: str, event: str) -> Any:
        """
        Simulate an event for a test mode email.

        Use this to test your webhook integrations without sending real emails.
        Only works for emails sent with test_mode=True.

        Args:
            email_id: Email ID (must be a test mode email)
            event: Event to simulate. One of: 'delivered', 'opened', 'clicked', 'bounced', 'complained'

        Returns:
            Simulate event response with success status

        Example:
            # Send a test email
            email = mailer.emails.send(
                from_email='sender@example.com',
                to='recipient@example.com',
                subject='Test',
                html='<p>Test</p>',
                test_mode=True,
            )

            # Simulate delivery event (triggers webhook)
            mailer.emails.simulate(email['id'], 'delivered')

            # Simulate open event
            mailer.emails.simulate(email['id'], 'opened')
        """
        return self.client.request(
            "POST",
            f"/api/emails/{email_id}/simulate",
            body={"event": event},
        )


class AsyncEmails:
    """Async email operations."""

    def __init__(self, client: "AsyncGetMailer") -> None:
        self.client = client

    async def send(
        self,
        from_email: str,
        to: Union[str, List[str]],
        subject: str,
        html: Optional[str] = None,
        text: Optional[str] = None,
        cc: Optional[Union[str, List[str]]] = None,
        bcc: Optional[Union[str, List[str]]] = None,
        reply_to: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        tags: Optional[List[str]] = None,
        scheduled_at: Optional[str] = None,
        test_mode: Optional[bool] = None,
    ) -> Any:
        """Send a single email (async)."""
        body: Dict[str, Any] = {
            "from": from_email,
            "to": _normalize_recipients(to),
            "subject": subject,
        }

        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if cc:
            body["cc"] = _normalize_recipients(cc)
        if bcc:
            body["bcc"] = _normalize_recipients(bcc)
        if reply_to:
            body["replyTo"] = reply_to
        if headers:
            body["headers"] = headers
        if tags:
            body["tags"] = tags
        if scheduled_at:
            body["scheduledAt"] = scheduled_at
        if test_mode is not None:
            body["testMode"] = test_mode

        return await self.client.request("POST", "/api/emails", body=body)

    async def send_template(
        self,
        from_email: str,
        to: Union[str, List[str]],
        template_id: str,
        variables: Optional[Dict[str, str]] = None,
        cc: Optional[Union[str, List[str]]] = None,
        bcc: Optional[Union[str, List[str]]] = None,
        reply_to: Optional[str] = None,
        headers: Optional[Dict[str, str]] = None,
        tags: Optional[List[str]] = None,
        scheduled_at: Optional[str] = None,
        test_mode: Optional[bool] = None,
    ) -> Any:
        """Send an email using a template (async)."""
        body: Dict[str, Any] = {
            "from": from_email,
            "to": _normalize_recipients(to),
            "templateId": template_id,
        }

        if variables:
            body["variables"] = variables
        if cc:
            body["cc"] = _normalize_recipients(cc)
        if bcc:
            body["bcc"] = _normalize_recipients(bcc)
        if reply_to:
            body["replyTo"] = reply_to
        if headers:
            body["headers"] = headers
        if tags:
            body["tags"] = tags
        if scheduled_at:
            body["scheduledAt"] = scheduled_at
        if test_mode is not None:
            body["testMode"] = test_mode

        return await self.client.request("POST", "/api/emails", body=body)

    async def send_batch(
        self,
        from_email: str,
        recipients: List[Union[str, Dict[str, Any]]],
        name: Optional[str] = None,
        subject: Optional[str] = None,
        html: Optional[str] = None,
        text: Optional[str] = None,
        template_id: Optional[str] = None,
        reply_to: Optional[str] = None,
    ) -> Any:
        """Send batch emails (async)."""
        body: Dict[str, Any] = {
            "from": from_email,
            "recipients": recipients,
        }

        if name:
            body["name"] = name
        if subject:
            body["subject"] = subject
        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if template_id:
            body["templateId"] = template_id
        if reply_to:
            body["replyTo"] = reply_to

        return await self.client.request("POST", "/api/batch", body=body)

    async def get(self, email_id: str) -> Any:
        """Get a single email by ID (async)."""
        return await self.client.request("GET", f"/api/emails/{email_id}")

    async def list(
        self,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> Any:
        """List sent emails (async)."""
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor

        return await self.client.request("GET", "/api/emails", query=query)

    async def list_batches(
        self,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> Any:
        """List batch jobs (async)."""
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor

        return await self.client.request("GET", "/api/batch", query=query)

    async def get_batch(self, batch_id: str) -> Any:
        """Get batch details (async)."""
        return await self.client.request("GET", f"/api/batch/{batch_id}")

    async def cancel_batch(self, batch_id: str) -> Any:
        """Cancel a batch (async)."""
        return await self.client.request("DELETE", "/api/batch", query={"id": batch_id})

    async def simulate(self, email_id: str, event: str) -> Any:
        """
        Simulate an event for a test mode email (async).

        Use this to test your webhook integrations without sending real emails.
        Only works for emails sent with test_mode=True.

        Args:
            email_id: Email ID (must be a test mode email)
            event: Event to simulate. One of: 'delivered', 'opened', 'clicked', 'bounced', 'complained'

        Returns:
            Simulate event response with success status
        """
        return await self.client.request(
            "POST",
            f"/api/emails/{email_id}/simulate",
            body={"event": event},
        )
