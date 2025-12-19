"""GetMailer API Client."""

import time
from typing import Any, Dict, Optional, Union
from urllib.parse import urljoin

import httpx

from .exceptions import (
    AuthenticationError,
    GetMailerError,
    NetworkError,
    NotFoundError,
    RateLimitError,
    ServerError,
    ValidationError,
)


class GetMailer:
    """
    GetMailer API Client.

    Example:
        client = GetMailer(api_key="gm_your_api_key")
        result = client.emails.send(
            from_email="hello@yourdomain.com",
            to=["user@example.com"],
            subject="Hello",
            html="<h1>Hello World!</h1>"
        )
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.getmailer.com",
        timeout: float = 30.0,
        max_retries: int = 3,
        debug: bool = False,
    ) -> None:
        """
        Initialize the GetMailer client.

        Args:
            api_key: Your GetMailer API key (must start with 'gm_')
            base_url: Base URL for the API (default: https://api.getmailer.com)
            timeout: Request timeout in seconds (default: 30.0)
            max_retries: Maximum number of retries for failed requests (default: 3)
            debug: Enable debug logging (default: False)

        Raises:
            ValidationError: If API key is invalid
        """
        if not api_key:
            raise ValidationError("API key is required")

        if not api_key.startswith("gm_"):
            raise ValidationError('Invalid API key format. API keys should start with "gm_"')

        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
        self.max_retries = max_retries
        self.debug = debug

        # Initialize resource classes (lazy import to avoid circular dependencies)
        from .audiences import Audiences
        from .domains import Domains
        from .emails import Emails
        from .templates import Templates
        from .validation import Validation
        from .webhooks import Webhooks

        self.emails = Emails(self)
        self.domains = Domains(self)
        self.templates = Templates(self)
        self.audiences = Audiences(self)
        self.webhooks = Webhooks(self)
        self.validation = Validation(self)

    def request(
        self,
        method: str,
        path: str,
        body: Optional[Any] = None,
        query: Optional[Dict[str, Union[str, int, bool, None]]] = None,
        headers: Optional[Dict[str, str]] = None,
        idempotency_key: Optional[str] = None,
    ) -> Any:
        """
        Make an HTTP request to the GetMailer API.

        Args:
            method: HTTP method
            path: API path
            body: Request body
            query: Query parameters
            headers: Additional headers
            idempotency_key: Idempotency key for safe retries

        Returns:
            Response data

        Raises:
            GetMailerError: On API errors
        """
        url = urljoin(self.base_url, path)

        # Build headers
        request_headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "getmailer-python/0.1.0",
        }
        if idempotency_key:
            request_headers["Idempotency-Key"] = idempotency_key
        if headers:
            request_headers.update(headers)

        # Build query parameters
        params: Dict[str, str] = {}
        if query:
            for key, value in query.items():
                if value is not None:
                    params[key] = str(value)

        last_error: Optional[Exception] = None
        attempt = 0

        while attempt <= self.max_retries:
            try:
                if self.debug:
                    print(f"[GetMailer] {method} {url}", body)

                response = httpx.request(
                    method=method,
                    url=url,
                    params=params,
                    json=body,
                    headers=request_headers,
                    timeout=self.timeout,
                )

                # Parse response
                try:
                    data = response.json() if response.text else None
                except Exception:
                    data = response.text

                if self.debug:
                    print(f"[GetMailer] Response:", {"status": response.status_code, "data": data})

                # Handle successful responses
                if response.is_success:
                    return data

                # Handle error responses
                error_message = (
                    data.get("error") if isinstance(data, dict) else None
                ) or f"Request failed with status {response.status_code}"
                error_details = data.get("details") if isinstance(data, dict) else None

                # Don't retry client errors (except rate limits)
                if 400 <= response.status_code < 500 and response.status_code != 429:
                    raise self._create_error(response.status_code, error_message, error_details)

                # Handle rate limits
                if response.status_code == 429:
                    retry_after = None
                    if isinstance(data, dict):
                        retry_after = data.get("retryAfter")
                    if not retry_after:
                        retry_after_header = response.headers.get("X-RateLimit-Reset")
                        retry_after = int(retry_after_header) if retry_after_header else 60

                    # Don't retry if this is the last attempt
                    if attempt >= self.max_retries:
                        raise RateLimitError(error_message, retry_after, error_details)

                    # Wait before retrying
                    time.sleep(retry_after)
                    attempt += 1
                    continue

                # Retry server errors
                if response.status_code >= 500:
                    last_error = self._create_error(response.status_code, error_message, error_details)

                    if attempt >= self.max_retries:
                        raise last_error

                    # Exponential backoff: 1s, 2s, 4s
                    time.sleep(2**attempt)
                    attempt += 1
                    continue

                # Other errors
                raise self._create_error(response.status_code, error_message, error_details)

            except (httpx.TimeoutException, httpx.NetworkError, httpx.ConnectError) as error:
                # Handle network errors
                last_error = NetworkError(f"Network error: {str(error)}", details=error)

                if attempt >= self.max_retries:
                    raise last_error

                time.sleep(2**attempt)
                attempt += 1
                continue

            except GetMailerError:
                # Re-raise GetMailer errors
                raise

            except Exception as error:
                # Wrap other errors
                raise GetMailerError(
                    f"Unexpected error: {str(error)}",
                    details=error,
                )

        # This should never happen, but TypeScript requires it
        raise last_error or GetMailerError("Max retries exceeded")

    def _create_error(self, status: int, message: str, details: Optional[Any] = None) -> GetMailerError:
        """Create appropriate error based on status code."""
        if status == 401:
            return AuthenticationError(message, details)
        elif status == 404:
            return NotFoundError(message, details)
        elif status == 400:
            return ValidationError(message, details)
        elif status == 429:
            return RateLimitError(message, details=details)
        elif status >= 500:
            return ServerError(message, status, details)
        else:
            return GetMailerError(message, status, details=details)


class AsyncGetMailer:
    """
    Async GetMailer API Client.

    Example:
        async with AsyncGetMailer(api_key="gm_your_api_key") as client:
            result = await client.emails.send(
                from_email="hello@yourdomain.com",
                to=["user@example.com"],
                subject="Hello",
                html="<h1>Hello World!</h1>"
            )
    """

    def __init__(
        self,
        api_key: str,
        base_url: str = "https://api.getmailer.com",
        timeout: float = 30.0,
        max_retries: int = 3,
        debug: bool = False,
    ) -> None:
        """
        Initialize the async GetMailer client.

        Args:
            api_key: Your GetMailer API key (must start with 'gm_')
            base_url: Base URL for the API
            timeout: Request timeout in seconds
            max_retries: Maximum number of retries for failed requests
            debug: Enable debug logging

        Raises:
            ValidationError: If API key is invalid
        """
        if not api_key:
            raise ValidationError("API key is required")

        if not api_key.startswith("gm_"):
            raise ValidationError('Invalid API key format. API keys should start with "gm_"')

        self.api_key = api_key
        self.base_url = base_url
        self.timeout = timeout
        self.max_retries = max_retries
        self.debug = debug

        self._client: Optional[httpx.AsyncClient] = None

        # Initialize resource classes (lazy import to avoid circular dependencies)
        from .audiences import AsyncAudiences
        from .domains import AsyncDomains
        from .emails import AsyncEmails
        from .templates import AsyncTemplates
        from .validation import AsyncValidation
        from .webhooks import AsyncWebhooks

        self.emails = AsyncEmails(self)
        self.domains = AsyncDomains(self)
        self.templates = AsyncTemplates(self)
        self.audiences = AsyncAudiences(self)
        self.webhooks = AsyncWebhooks(self)
        self.validation = AsyncValidation(self)

    async def request(
        self,
        method: str,
        path: str,
        body: Optional[Any] = None,
        query: Optional[Dict[str, Union[str, int, bool, None]]] = None,
        headers: Optional[Dict[str, str]] = None,
        idempotency_key: Optional[str] = None,
    ) -> Any:
        """
        Make an async HTTP request to the GetMailer API.

        Args:
            method: HTTP method
            path: API path
            body: Request body
            query: Query parameters
            headers: Additional headers
            idempotency_key: Idempotency key for safe retries

        Returns:
            Response data

        Raises:
            GetMailerError: On API errors
        """
        if self._client is None:
            self._client = httpx.AsyncClient()

        url = urljoin(self.base_url, path)

        # Build headers
        request_headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
            "User-Agent": "getmailer-python/0.1.0",
        }
        if idempotency_key:
            request_headers["Idempotency-Key"] = idempotency_key
        if headers:
            request_headers.update(headers)

        # Build query parameters
        params: Dict[str, str] = {}
        if query:
            for key, value in query.items():
                if value is not None:
                    params[key] = str(value)

        last_error: Optional[Exception] = None
        attempt = 0

        while attempt <= self.max_retries:
            try:
                if self.debug:
                    print(f"[GetMailer] {method} {url}", body)

                response = await self._client.request(
                    method=method,
                    url=url,
                    params=params,
                    json=body,
                    headers=request_headers,
                    timeout=self.timeout,
                )

                # Parse response
                try:
                    data = response.json() if response.text else None
                except Exception:
                    data = response.text

                if self.debug:
                    print(f"[GetMailer] Response:", {"status": response.status_code, "data": data})

                # Handle successful responses
                if response.is_success:
                    return data

                # Handle error responses
                error_message = (
                    data.get("error") if isinstance(data, dict) else None
                ) or f"Request failed with status {response.status_code}"
                error_details = data.get("details") if isinstance(data, dict) else None

                # Don't retry client errors (except rate limits)
                if 400 <= response.status_code < 500 and response.status_code != 429:
                    raise self._create_error(response.status_code, error_message, error_details)

                # Handle rate limits
                if response.status_code == 429:
                    retry_after = None
                    if isinstance(data, dict):
                        retry_after = data.get("retryAfter")
                    if not retry_after:
                        retry_after_header = response.headers.get("X-RateLimit-Reset")
                        retry_after = int(retry_after_header) if retry_after_header else 60

                    # Don't retry if this is the last attempt
                    if attempt >= self.max_retries:
                        raise RateLimitError(error_message, retry_after, error_details)

                    # Wait before retrying
                    import asyncio

                    await asyncio.sleep(retry_after)
                    attempt += 1
                    continue

                # Retry server errors
                if response.status_code >= 500:
                    last_error = self._create_error(response.status_code, error_message, error_details)

                    if attempt >= self.max_retries:
                        raise last_error

                    # Exponential backoff: 1s, 2s, 4s
                    import asyncio

                    await asyncio.sleep(2**attempt)
                    attempt += 1
                    continue

                # Other errors
                raise self._create_error(response.status_code, error_message, error_details)

            except (httpx.TimeoutException, httpx.NetworkError, httpx.ConnectError) as error:
                # Handle network errors
                last_error = NetworkError(f"Network error: {str(error)}", details=error)

                if attempt >= self.max_retries:
                    raise last_error

                import asyncio

                await asyncio.sleep(2**attempt)
                attempt += 1
                continue

            except GetMailerError:
                # Re-raise GetMailer errors
                raise

            except Exception as error:
                # Wrap other errors
                raise GetMailerError(
                    f"Unexpected error: {str(error)}",
                    details=error,
                )

        # This should never happen, but TypeScript requires it
        raise last_error or GetMailerError("Max retries exceeded")

    def _create_error(self, status: int, message: str, details: Optional[Any] = None) -> GetMailerError:
        """Create appropriate error based on status code."""
        if status == 401:
            return AuthenticationError(message, details)
        elif status == 404:
            return NotFoundError(message, details)
        elif status == 400:
            return ValidationError(message, details)
        elif status == 429:
            return RateLimitError(message, details=details)
        elif status >= 500:
            return ServerError(message, status, details)
        else:
            return GetMailerError(message, status, details=details)

    async def __aenter__(self) -> "AsyncGetMailer":
        """Async context manager entry."""
        return self

    async def __aexit__(self, *args: Any) -> None:
        """Async context manager exit."""
        if self._client:
            await self._client.aclose()
