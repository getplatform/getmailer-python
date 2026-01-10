# GetMailer Python SDK

The official Python SDK for the [GetMailer](https://getmailer.com) email API.

## Installation

```bash
pip install getmailer
```

## Quick Start

```python
from getmailer import GetMailer

# Initialize the client
client = GetMailer(api_key="gm_your_api_key_here")

# Send a simple email
result = client.emails.send(
    from_email="hello@yourdomain.com",
    to=["user@example.com"],
    subject="Hello from GetMailer!",
    html="<h1>Welcome</h1><p>This is your first email.</p>",
)

print(f"Email sent! ID: {result['id']}")
```

## Async Usage

```python
from getmailer import AsyncGetMailer

async def send_email():
    async with AsyncGetMailer(api_key="gm_your_api_key_here") as client:
        result = await client.emails.send(
            from_email="hello@yourdomain.com",
            to=["user@example.com"],
            subject="Hello Async!",
            html="<p>Sent with async/await</p>",
        )
        print(f"Email sent! ID: {result['id']}")
```

## Features

- **Sync and Async Support**: Use either synchronous or asynchronous clients
- **Type Hints**: Full type annotations for better IDE support
- **Automatic Retries**: Built-in retry logic with exponential backoff
- **Email Validation**: Verify email addresses before sending
- **Template Support**: Send emails using predefined templates
- **Batch Sending**: Send multiple emails efficiently
- **Domain Management**: Manage and verify sending domains
- **Webhook Configuration**: Set up event webhooks

## API Reference

### Email Operations

#### Send Email

```python
result = client.emails.send(
    from_email="sender@yourdomain.com",
    to=["recipient@example.com"],
    subject="Email Subject",
    html="<p>HTML content</p>",
    text="Plain text content",  # Optional
    cc=["cc@example.com"],      # Optional
    bcc=["bcc@example.com"],    # Optional
    reply_to="reply@yourdomain.com",  # Optional
    tags=["newsletter", "marketing"],  # Optional
    scheduled_at="2024-12-25T10:00:00Z",  # Optional
)
```

#### Send with Template

```python
result = client.emails.send_template(
    from_email="sender@yourdomain.com",
    to=["recipient@example.com"],
    template_id="welcome-email",
    variables={
        "name": "John Doe",
        "activation_link": "https://example.com/activate/token",
    },
)
```

#### Send Batch Emails

```python
result = client.emails.send_batch(
    from_email="sender@yourdomain.com",
    subject="Weekly Newsletter",
    html="<p>Hello {{name}}, this week's updates...</p>",
    recipients=[
        {"to": "user1@example.com", "variables": {"name": "Alice"}},
        {"to": "user2@example.com", "variables": {"name": "Bob"}},
    ],
)
```

#### Get Email Details

```python
email = client.emails.get("email_id")
print(f"Status: {email['status']}")
```

#### List Emails

```python
emails = client.emails.list(limit=50)
for email in emails["emails"]:
    print(f"{email['id']}: {email['subject']}")
```

### Domain Management

#### List Domains

```python
domains = client.domains.list()
for domain in domains["domains"]:
    print(f"{domain['name']}: Verified={domain['verified']}")
```

#### Add Domain

```python
result = client.domains.add(name="yourdomain.com")
domain = result["domain"]

# Display DNS records to add
for record in domain["dnsRecords"]:
    print(f"{record['type']} {record['name']} = {record['value']}")
```

#### Verify Domain

```python
result = client.domains.verify(domain_id="domain_id")
domain = result["domain"]
print(f"Verified: {domain['verified']}")
```

### Template Management

#### List Templates

```python
templates = client.templates.list()
for template in templates["templates"]:
    print(f"{template['name']}: {template['subject']}")
```

#### Create Template

```python
template = client.templates.create(
    name="Welcome Email",
    subject="Welcome to {{company_name}}!",
    html="<h1>Welcome {{user_name}}</h1>",
)
```

#### Update Template

```python
template = client.templates.update(
    id="template_id",
    subject="Updated subject",
    html="<h1>New content</h1>",
)
```

### Audience Management

#### Create Audience

```python
result = client.audiences.create(
    name="Newsletter Subscribers",
    description="Main newsletter list",
)
audience = result["audience"]
```

#### Add Contacts

```python
# Add single contact
result = client.audiences.contacts("audience_id").add(
    email="user@example.com",
    first_name="John",
    last_name="Doe",
    custom_fields={"plan": "premium"},
)

# Add multiple contacts
result = client.audiences.contacts("audience_id").add_bulk(
    contacts=[
        {"email": "user1@example.com", "firstName": "Alice"},
        {"email": "user2@example.com", "firstName": "Bob"},
    ]
)
print(f"Created: {result['created']}, Failed: {result['failed']}")
```

#### List Contacts

```python
contacts = client.audiences.contacts("audience_id").list(
    subscribed=True,
    limit=100,
)
```

### Email Validation

#### Validate Single Email

```python
result = client.validation.verify("user@example.com")
if result["valid"]:
    print(f"Email is valid! Risk: {result['details']['risk']}")
else:
    print("Email is invalid")
```

#### Validate Multiple Emails

```python
result = client.validation.verify_batch([
    "user1@example.com",
    "user2@example.com",
    "invalid-email",
])
print(f"Valid: {result['summary']['valid']}, Invalid: {result['summary']['invalid']}")
```

### Webhook Management

#### Get Available Event Types

```python
from getmailer.webhooks import WEBHOOK_EVENTS

# Use the constant for local validation
print(WEBHOOK_EVENTS)  # ['SENT', 'DELIVERED', 'OPENED', 'CLICKED', 'BOUNCED', 'COMPLAINED', 'FAILED']

# Or fetch from API (source of truth)
event_types = client.webhooks.get_event_types()
print(event_types['email'])       # Email events
print(event_types['automation'])  # Automation events
print(event_types['all'])         # All events
```

#### Create Webhook

```python
webhook = client.webhooks.create(
    name="Email Events",
    url="https://yourdomain.com/webhooks/email-events",
    events=["SENT", "DELIVERED", "BOUNCED"],
)
print(f"Webhook secret: {webhook['secret']}")
```

## Configuration

### Client Options

```python
client = GetMailer(
    api_key="gm_your_api_key",
    base_url="https://api.getmailer.co",  # Optional
    timeout=30.0,  # Request timeout in seconds (default: 30)
    max_retries=3,  # Maximum retry attempts (default: 3)
    debug=False,   # Enable debug logging (default: False)
)
```

### Error Handling

```python
from getmailer import (
    GetMailerError,
    AuthenticationError,
    ValidationError,
    RateLimitError,
    NotFoundError,
    ServerError,
    NetworkError,
)

try:
    result = client.emails.send(
        from_email="sender@yourdomain.com",
        to=["recipient@example.com"],
        subject="Test",
        html="<p>Test</p>",
    )
except AuthenticationError:
    print("Invalid API key")
except ValidationError as e:
    print(f"Validation error: {e.message}")
except RateLimitError as e:
    print(f"Rate limited. Retry after {e.retry_after} seconds")
except NotFoundError:
    print("Resource not found")
except ServerError:
    print("Server error occurred")
except NetworkError:
    print("Network connection error")
except GetMailerError as e:
    print(f"API error: {e.message}")
```

## Development

### Installing Development Dependencies

```bash
pip install -e ".[dev]"
```

### Running Tests

```bash
pytest
```

### Type Checking

```bash
mypy getmailer
```

### Code Formatting

```bash
black getmailer tests
ruff check getmailer tests
```

## Requirements

- Python >= 3.8
- httpx >= 0.24.0
- typing-extensions >= 4.0.0 (for Python < 3.11)

## License

MIT License - see LICENSE file for details.

## Support

- Documentation: https://docs.getmailer.com
- Email: support@getmailer.com
- GitHub Issues: https://github.com/getplatform/getmailer/issues
