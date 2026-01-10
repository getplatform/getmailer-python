# GetMailer Python SDK - Package Information

## Overview

The GetMailer Python SDK is a complete, pip-installable package that provides both synchronous and asynchronous interfaces for interacting with the GetMailer email API.

## Package Structure

```
packages/sdk-python/
├── pyproject.toml          # Modern Python package configuration
├── setup.py                # Backwards compatibility setup file
├── README.md               # Comprehensive user documentation
├── LICENSE                 # MIT License
├── MANIFEST.in             # Package manifest for distribution
├── .gitignore              # Git ignore patterns
├── examples.py             # Usage examples
├── getmailer/              # Main package directory
│   ├── __init__.py         # Package exports
│   ├── client.py           # GetMailer and AsyncGetMailer clients
│   ├── types.py            # Type definitions (dataclasses)
│   ├── emails.py           # Email operations (sync & async)
│   ├── domains.py          # Domain management (sync & async)
│   ├── templates.py        # Template operations (sync & async)
│   ├── audiences.py        # Audience & contact management (sync & async)
│   ├── webhooks.py         # Webhook configuration (sync & async)
│   ├── validation.py       # Email validation (sync & async)
│   ├── exceptions.py       # Custom exception classes
│   ├── utils.py            # Helper utilities
│   └── py.typed            # PEP 561 type marker
└── tests/
    └── test_client.py      # Basic unit tests
```

## Installation

### From PyPI (when published)

```bash
pip install getmailer
```

### From Source (Development)

```bash
cd packages/sdk-python
pip install -e ".[dev]"
```

## Features

### 1. Dual Client Support

- **Synchronous Client** (`GetMailer`): For traditional synchronous code
- **Asynchronous Client** (`AsyncGetMailer`): For async/await code with context manager support

### 2. Complete API Coverage

- ✅ Email sending (single, template, batch)
- ✅ Domain management (add, verify, delete)
- ✅ Template operations (create, update, list, delete)
- ✅ Audience & contact management
- ✅ Email validation (single & batch)
- ✅ Webhook configuration

### 3. Robust Error Handling

Custom exceptions for different error scenarios:
- `AuthenticationError` (401)
- `ValidationError` (400)
- `RateLimitError` (429) with retry_after information
- `NotFoundError` (404)
- `ServerError` (5xx)
- `NetworkError` (connection issues)

### 4. Automatic Retry Logic

- Exponential backoff for server errors (1s, 2s, 4s)
- Rate limit handling with configurable retry_after
- Network error retries
- Configurable max_retries (default: 3)

### 5. Type Safety

- Full type hints throughout the codebase
- Python 3.8+ compatible
- PEP 561 compliant (py.typed marker)
- Comprehensive type definitions using dataclasses

### 6. Developer Experience

- Debug mode for request/response logging
- Configurable timeouts
- Custom base URL support
- Comprehensive examples
- Clear error messages

## Quick Start

### Synchronous Usage

```python
from getmailer import GetMailer

client = GetMailer(api_key="gm_your_api_key")

result = client.emails.send(
    from_email="hello@yourdomain.com",
    to=["user@example.com"],
    subject="Hello!",
    html="<h1>Welcome</h1>",
)

print(f"Email sent! ID: {result['id']}")
```

### Asynchronous Usage

```python
from getmailer import AsyncGetMailer

async def send_email():
    async with AsyncGetMailer(api_key="gm_your_api_key") as client:
        result = await client.emails.send(
            from_email="hello@yourdomain.com",
            to=["user@example.com"],
            subject="Hello Async!",
            html="<p>Sent with async/await</p>",
        )
        print(f"Email sent! ID: {result['id']}")
```

## API Reference

### Client Configuration

```python
client = GetMailer(
    api_key="gm_your_api_key",      # Required: API key (must start with gm_)
    base_url="https://api.getmailer.co",  # Optional: API base URL
    timeout=30.0,                    # Optional: Request timeout in seconds
    max_retries=3,                   # Optional: Maximum retry attempts
    debug=False,                     # Optional: Enable debug logging
)
```

### Email Operations

**Send Email:**
```python
client.emails.send(from_email, to, subject, html=None, text=None, cc=None, bcc=None, 
                  reply_to=None, headers=None, tags=None, scheduled_at=None, test_mode=None)
```

**Send Template Email:**
```python
client.emails.send_template(from_email, to, template_id, variables=None, cc=None, bcc=None,
                            reply_to=None, headers=None, tags=None, scheduled_at=None, test_mode=None)
```

**Send Batch:**
```python
client.emails.send_batch(from_email, recipients, name=None, subject=None, html=None, 
                        text=None, template_id=None, reply_to=None)
```

**Get Email:**
```python
client.emails.get(email_id)
```

**List Emails:**
```python
client.emails.list(limit=None, cursor=None)
```

### Domain Operations

**List Domains:**
```python
client.domains.list()
```

**Add Domain:**
```python
client.domains.add(name)
```

**Verify Domain:**
```python
client.domains.verify(domain_id)
```

**Delete Domain:**
```python
client.domains.delete(domain_id)
```

### Template Operations

**List Templates:**
```python
client.templates.list(limit=None, cursor=None)
```

**Get Template:**
```python
client.templates.get(template_id)
```

**Create Template:**
```python
client.templates.create(name, subject, html=None, text=None, is_react=None, react_source=None)
```

**Update Template:**
```python
client.templates.update(id, name=None, subject=None, html=None, text=None, 
                       react_source=None, create_version=None)
```

**Delete Template:**
```python
client.templates.delete(template_id)
```

### Audience Operations

**List Audiences:**
```python
client.audiences.list(limit=None, cursor=None)
```

**Get Audience:**
```python
client.audiences.get(audience_id)
```

**Create Audience:**
```python
client.audiences.create(name, description=None)
```

**Delete Audience:**
```python
client.audiences.delete(audience_id)
```

**Manage Contacts:**
```python
# Get contact operations for an audience
contacts = client.audiences.contacts(audience_id)

# List contacts
contacts.list(subscribed=None, search=None, limit=None, cursor=None)

# Add single contact
contacts.add(email, first_name=None, last_name=None, custom_fields=None)

# Add multiple contacts
contacts.add_bulk(contacts=[{"email": "...", "firstName": "...", ...}])

# Remove contacts
contacts.remove(emails=["email1@example.com", "email2@example.com"])
```

### Validation Operations

**Verify Single Email:**
```python
client.validation.verify(email)
```

**Verify Batch:**
```python
client.validation.verify_batch(emails)
```

### Webhook Operations

**List Webhooks:**
```python
client.webhooks.list()
```

**Create Webhook:**
```python
client.webhooks.create(name, url, events=None)
```

**Update Webhook:**
```python
client.webhooks.update(id, name=None, url=None, events=None, enabled=None)
```

**Delete Webhook:**
```python
client.webhooks.delete(webhook_id)
```

## Development

### Running Tests

```bash
pytest
pytest -v                 # Verbose output
pytest --cov=getmailer   # With coverage
```

### Type Checking

```bash
mypy getmailer
```

### Code Formatting

```bash
black getmailer tests
ruff check getmailer tests
ruff check --fix getmailer tests  # Auto-fix issues
```

### Building the Package

```bash
python -m build
```

This creates:
- `dist/getmailer-0.1.0.tar.gz` (source distribution)
- `dist/getmailer-0.1.0-py3-none-any.whl` (wheel distribution)

### Publishing to PyPI

```bash
# Test PyPI first
python -m twine upload --repository testpypi dist/*

# Production PyPI
python -m twine upload dist/*
```

## Dependencies

### Core Dependencies

- **httpx** (>=0.24.0): Modern HTTP client with sync & async support
- **typing-extensions** (>=4.0.0): Extended typing support for Python <3.11

### Development Dependencies

- **pytest** (>=7.0.0): Testing framework
- **pytest-asyncio** (>=0.21.0): Async test support
- **pytest-httpx** (>=0.22.0): HTTP mocking for tests
- **pytest-cov** (>=4.0.0): Code coverage
- **black** (>=23.0.0): Code formatting
- **mypy** (>=1.0.0): Static type checking
- **ruff** (>=0.1.0): Fast Python linter

## Compatibility

- **Python Version**: >=3.8
- **Platforms**: All (OS independent)
- **Type Checking**: Full support (PEP 561 compliant)

## Best Practices

### 1. Use Environment Variables for API Keys

```python
import os
from getmailer import GetMailer

client = GetMailer(api_key=os.environ["GETMAILER_API_KEY"])
```

### 2. Use Async Client for High-Throughput Applications

```python
async with AsyncGetMailer(api_key=api_key) as client:
    tasks = [client.emails.send(...) for _ in range(100)]
    results = await asyncio.gather(*tasks)
```

### 3. Handle Errors Appropriately

```python
from getmailer import GetMailerError, RateLimitError

try:
    result = client.emails.send(...)
except RateLimitError as e:
    await asyncio.sleep(e.retry_after)
    # Retry the request
except GetMailerError as e:
    logger.error(f"Email failed: {e.message}", extra={"details": e.details})
```

### 4. Enable Debug Mode During Development

```python
client = GetMailer(api_key="gm_test", debug=True)
# Prints all requests and responses
```

## License

MIT License - See LICENSE file for details.

## Support

- **Documentation**: https://docs.getmailer.com
- **GitHub**: https://github.com/getplatform/getmailer
- **Issues**: https://github.com/getplatform/getmailer/issues
- **Email**: support@getmailer.com
