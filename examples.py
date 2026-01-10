"""Examples for using the GetMailer Python SDK."""

import asyncio
from getmailer import GetMailer, AsyncGetMailer

# Replace with your actual API key
API_KEY = "gm_your_api_key_here"


def basic_email_example():
    """Example: Send a basic email."""
    client = GetMailer(api_key=API_KEY)

    result = client.emails.send(
        from_email="hello@yourdomain.com",
        to=["user@example.com"],
        subject="Hello from GetMailer!",
        html="<h1>Welcome</h1><p>This is your first email.</p>",
        text="Welcome! This is your first email.",
    )

    print(f"Email sent! ID: {result['id']}, Status: {result['status']}")


def template_email_example():
    """Example: Send email with template."""
    client = GetMailer(api_key=API_KEY)

    # First, create a template
    template = client.templates.create(
        name="Welcome Email",
        subject="Welcome to {{company_name}}, {{user_name}}!",
        html="<h1>Welcome {{user_name}}</h1><p>Thanks for joining {{company_name}}!</p>",
    )

    # Send email using the template
    result = client.emails.send_template(
        from_email="welcome@yourdomain.com",
        to=["user@example.com"],
        template_id=template["id"],
        variables={
            "user_name": "John Doe",
            "company_name": "Acme Inc",
        },
    )

    print(f"Template email sent! ID: {result['id']}")


def batch_email_example():
    """Example: Send batch emails."""
    client = GetMailer(api_key=API_KEY)

    result = client.emails.send_batch(
        name="Weekly Newsletter",
        from_email="newsletter@yourdomain.com",
        subject="This Week's Updates",
        html="<p>Hello {{name}}, here are this week's updates...</p>",
        recipients=[
            {"to": "user1@example.com", "variables": {"name": "Alice"}},
            {"to": "user2@example.com", "variables": {"name": "Bob"}},
            {"to": "user3@example.com", "variables": {"name": "Charlie"}},
        ],
    )

    print(f"Batch created! ID: {result['id']}, Total: {result['totalCount']}")


def domain_management_example():
    """Example: Manage domains."""
    client = GetMailer(api_key=API_KEY)

    # Add a new domain
    result = client.domains.add(name="yourdomain.com")
    domain = result["domain"]

    print(f"Domain added: {domain['name']}")
    print("\nAdd these DNS records to verify your domain:")
    for record in domain["dnsRecords"]:
        print(f"  {record['type']: <6} {record['name']: <30} {record['value']}")

    # Verify domain (after DNS records are added)
    # result = client.domains.verify(domain_id=domain["id"])
    # print(f"Domain verified: {result['domain']['verified']}")


def email_validation_example():
    """Example: Validate email addresses."""
    client = GetMailer(api_key=API_KEY)

    # Validate single email
    result = client.validation.verify("user@example.com")

    print(f"Email: {result['details']['email']}")
    print(f"Valid: {result['valid']}")
    print(f"Risk: {result['details']['risk']}")
    print(f"Score: {result['details']['score']}")

    # Batch validation
    batch_result = client.validation.verify_batch([
        "valid@example.com",
        "invalid@disposable.com",
        "test@test.com",
    ])

    print(f"\nBatch validation:")
    print(f"Total: {batch_result['summary']['total']}")
    print(f"Valid: {batch_result['summary']['valid']}")
    print(f"Invalid: {batch_result['summary']['invalid']}")


def audience_management_example():
    """Example: Manage audiences and contacts."""
    client = GetMailer(api_key=API_KEY)

    # Create an audience
    result = client.audiences.create(
        name="Newsletter Subscribers",
        description="Main newsletter mailing list",
    )
    audience = result["audience"]

    print(f"Audience created: {audience['name']} (ID: {audience['id']})")

    # Add contacts to the audience
    result = client.audiences.contacts(audience["id"]).add_bulk(
        contacts=[
            {
                "email": "user1@example.com",
                "firstName": "Alice",
                "lastName": "Smith",
                "customFields": {"plan": "premium"},
            },
            {
                "email": "user2@example.com",
                "firstName": "Bob",
                "lastName": "Jones",
                "customFields": {"plan": "free"},
            },
        ]
    )

    print(f"Contacts added - Created: {result['created']}, Failed: {result['failed']}")

    # List contacts
    contacts = client.audiences.contacts(audience["id"]).list(
        subscribed=True,
        limit=10,
    )

    print(f"\nContacts in audience:")
    for contact in contacts["contacts"]:
        print(f"  {contact['email']} - {contact['firstName']} {contact['lastName']}")


def webhook_example():
    """Example: Create and manage webhooks."""
    client = GetMailer(api_key=API_KEY)

    # Create a webhook
    webhook = client.webhooks.create(
        name="Email Events Webhook",
        url="https://yourdomain.com/webhooks/getmailer",
        events=["SENT", "DELIVERED", "OPENED", "CLICKED", "BOUNCED", "COMPLAINED", "FAILED"],
    )

    print(f"Webhook created: {webhook['name']}")
    print(f"Webhook URL: {webhook['url']}")
    print(f"Webhook secret: {webhook['secret']}")
    print(f"Events: {', '.join(webhook['events'])}")

    # List all webhooks
    webhooks = client.webhooks.list()
    print(f"\nTotal webhooks: {len(webhooks['webhooks'])}")


async def async_email_example():
    """Example: Send email using async client."""
    async with AsyncGetMailer(api_key=API_KEY) as client:
        result = await client.emails.send(
            from_email="hello@yourdomain.com",
            to=["user@example.com"],
            subject="Hello from Async GetMailer!",
            html="<p>This email was sent using async/await!</p>",
        )

        print(f"Async email sent! ID: {result['id']}")


def error_handling_example():
    """Example: Handle errors properly."""
    from getmailer import (
        GetMailerError,
        AuthenticationError,
        ValidationError,
        RateLimitError,
        NotFoundError,
    )

    client = GetMailer(api_key=API_KEY)

    try:
        # This will fail if the template doesn't exist
        result = client.emails.send_template(
            from_email="test@example.com",
            to=["user@example.com"],
            template_id="non_existent_template",
            variables={},
        )
    except AuthenticationError:
        print("Authentication failed. Check your API key.")
    except ValidationError as e:
        print(f"Validation error: {e.message}")
        if e.details:
            print(f"Details: {e.details}")
    except RateLimitError as e:
        print(f"Rate limit exceeded. Retry after {e.retry_after} seconds.")
    except NotFoundError as e:
        print(f"Resource not found: {e.message}")
    except GetMailerError as e:
        print(f"An error occurred: {e.message}")
        if e.status:
            print(f"Status code: {e.status}")


if __name__ == "__main__":
    # Run synchronous examples
    print("=== Basic Email Example ===")
    # basic_email_example()

    print("\n=== Template Email Example ===")
    # template_email_example()

    print("\n=== Batch Email Example ===")
    # batch_email_example()

    print("\n=== Domain Management Example ===")
    # domain_management_example()

    print("\n=== Email Validation Example ===")
    # email_validation_example()

    print("\n=== Audience Management Example ===")
    # audience_management_example()

    print("\n=== Webhook Example ===")
    # webhook_example()

    print("\n=== Error Handling Example ===")
    # error_handling_example()

    # Run async example
    print("\n=== Async Email Example ===")
    # asyncio.run(async_email_example())

    print("\nUncomment the examples you want to run!")
