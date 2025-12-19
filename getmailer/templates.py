"""Template operations for the GetMailer SDK."""

from typing import TYPE_CHECKING, Any, Dict, Optional

if TYPE_CHECKING:
    from .client import AsyncGetMailer, GetMailer


class Templates:
    """Template operations."""

    def __init__(self, client: "GetMailer") -> None:
        self.client = client

    def list(
        self,
        limit: Optional[int] = None,
        cursor: Optional[str] = None,
    ) -> Any:
        """List all templates."""
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor
        return self.client.request("GET", "/api/templates", query=query)

    def get(self, template_id: str) -> Any:
        """Get a single template by ID."""
        return self.client.request("GET", f"/api/templates/{template_id}")

    def create(
        self,
        name: str,
        subject: str,
        html: Optional[str] = None,
        text: Optional[str] = None,
        is_react: Optional[bool] = None,
        react_source: Optional[str] = None,
    ) -> Any:
        """Create a new template."""
        body: Dict[str, Any] = {"name": name, "subject": subject}
        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if is_react is not None:
            body["isReact"] = is_react
        if react_source:
            body["reactSource"] = react_source
        return self.client.request("POST", "/api/templates", body=body)

    def update(
        self,
        id: str,
        name: Optional[str] = None,
        subject: Optional[str] = None,
        html: Optional[str] = None,
        text: Optional[str] = None,
        react_source: Optional[str] = None,
        create_version: Optional[bool] = None,
    ) -> Any:
        """Update an existing template."""
        body: Dict[str, Any] = {"id": id}
        if name:
            body["name"] = name
        if subject:
            body["subject"] = subject
        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if react_source:
            body["reactSource"] = react_source
        if create_version is not None:
            body["createVersion"] = create_version
        return self.client.request("PUT", "/api/templates", body=body)

    def delete(self, template_id: str) -> Any:
        """Delete a template."""
        return self.client.request("DELETE", "/api/templates", query={"id": template_id})


class AsyncTemplates:
    """Async template operations."""

    def __init__(self, client: "AsyncGetMailer") -> None:
        self.client = client

    async def list(self, limit: Optional[int] = None, cursor: Optional[str] = None) -> Any:
        """List all templates (async)."""
        query: Dict[str, Any] = {}
        if limit:
            query["limit"] = limit
        if cursor:
            query["cursor"] = cursor
        return await self.client.request("GET", "/api/templates", query=query)

    async def get(self, template_id: str) -> Any:
        """Get a single template by ID (async)."""
        return await self.client.request("GET", f"/api/templates/{template_id}")

    async def create(
        self, name: str, subject: str, html: Optional[str] = None, text: Optional[str] = None,
        is_react: Optional[bool] = None, react_source: Optional[str] = None
    ) -> Any:
        """Create a new template (async)."""
        body: Dict[str, Any] = {"name": name, "subject": subject}
        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if is_react is not None:
            body["isReact"] = is_react
        if react_source:
            body["reactSource"] = react_source
        return await self.client.request("POST", "/api/templates", body=body)

    async def update(
        self, id: str, name: Optional[str] = None, subject: Optional[str] = None,
        html: Optional[str] = None, text: Optional[str] = None, react_source: Optional[str] = None,
        create_version: Optional[bool] = None
    ) -> Any:
        """Update an existing template (async)."""
        body: Dict[str, Any] = {"id": id}
        if name:
            body["name"] = name
        if subject:
            body["subject"] = subject
        if html:
            body["html"] = html
        if text:
            body["text"] = text
        if react_source:
            body["reactSource"] = react_source
        if create_version is not None:
            body["createVersion"] = create_version
        return await self.client.request("PUT", "/api/templates", body=body)

    async def delete(self, template_id: str) -> Any:
        """Delete a template (async)."""
        return await self.client.request("DELETE", "/api/templates", query={"id": template_id})
