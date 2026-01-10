"""Type definitions for the GetMailer SDK."""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Literal, Optional, Union


@dataclass
class GetMailerConfig:
    """Configuration options for the GetMailer client."""

    api_key: str
    base_url: str = "https://api.getmailer.com"
    timeout: float = 30.0
    max_retries: int = 3
    debug: bool = False


# Email types

@dataclass
class SendEmailRequest:
    """Email sending options."""

    from_email: str
    to: Union[str, List[str]]
    subject: str
    html: Optional[str] = None
    text: Optional[str] = None
    cc: Optional[Union[str, List[str]]] = None
    bcc: Optional[Union[str, List[str]]] = None
    reply_to: Optional[str] = None
    headers: Optional[Dict[str, str]] = None
    tags: Optional[List[str]] = None
    scheduled_at: Optional[str] = None
    test_mode: Optional[bool] = None


@dataclass
class SendTemplateEmailRequest:
    """Template email sending options."""

    from_email: str
    to: Union[str, List[str]]
    template_id: str
    variables: Optional[Dict[str, str]] = None
    cc: Optional[Union[str, List[str]]] = None
    bcc: Optional[Union[str, List[str]]] = None
    reply_to: Optional[str] = None
    headers: Optional[Dict[str, str]] = None
    tags: Optional[List[str]] = None
    scheduled_at: Optional[str] = None
    test_mode: Optional[bool] = None


EmailStatus = Literal["sent", "scheduled", "queued", "failed"]

# Test mode simulation types

SimulatableEvent = Literal["delivered", "opened", "clicked", "bounced", "complained"]


@dataclass
class SimulateEventResponse:
    """Simulate event response."""

    success: bool
    email_id: str
    event: SimulatableEvent
    message: str


@dataclass
class EmailResponse:
    """Email response."""

    id: str
    from_email: str
    to: List[str]
    subject: str
    status: EmailStatus
    scheduled_at: Optional[str] = None
    tags: Optional[List[str]] = None
    suppressed_recipients: Optional[List[str]] = None
    test_mode: Optional[bool] = None


DetailedEmailStatus = Literal["QUEUED", "SENT", "DELIVERED", "BOUNCED", "COMPLAINED", "FAILED", "PENDING"]


@dataclass
class Email:
    """Email details."""

    id: str
    from_email: str
    to: List[str]
    subject: str
    status: DetailedEmailStatus
    created_at: str
    sent_at: Optional[str] = None


@dataclass
class EmailListResponse:
    """Email list response."""

    emails: List[Email]
    next_cursor: Optional[str] = None


@dataclass
class BatchRecipient:
    """Batch recipient."""

    to: str
    variables: Optional[Dict[str, str]] = None


@dataclass
class SendBatchEmailRequest:
    """Batch email request."""

    from_email: str
    recipients: List[Union[str, BatchRecipient]]
    name: Optional[str] = None
    subject: Optional[str] = None
    html: Optional[str] = None
    text: Optional[str] = None
    template_id: Optional[str] = None
    reply_to: Optional[str] = None


@dataclass
class BatchResponse:
    """Batch response."""

    id: str
    status: str
    total_count: int
    created_at: str
    name: Optional[str] = None


@dataclass
class Batch:
    """Batch details."""

    id: str
    status: str
    total_count: int
    sent_count: int
    failed_count: int
    created_at: str
    name: Optional[str] = None
    started_at: Optional[str] = None
    completed_at: Optional[str] = None


@dataclass
class BatchListResponse:
    """Batch list response."""

    batches: List[Batch]
    next_cursor: Optional[str] = None


# Domain types

@dataclass
class DnsRecord:
    """DNS record."""

    type: str
    name: str
    value: str
    verified: Optional[bool] = None


@dataclass
class Domain:
    """Domain."""

    id: str
    name: str
    verified: bool
    dns_records: List[DnsRecord]
    created_at: str


@dataclass
class DomainListResponse:
    """Domain list response."""

    domains: List[Domain]


@dataclass
class AddDomainRequest:
    """Add domain request."""

    name: str


@dataclass
class VerifyDomainRequest:
    """Verify domain request."""

    domain_id: str


# Template types

@dataclass
class Template:
    """Email template."""

    id: str
    name: str
    subject: str
    created_at: str
    updated_at: str
    variables: Optional[List[str]] = None
    is_react: Optional[bool] = None
    version: Optional[int] = None
    is_active: Optional[bool] = None
    parent_id: Optional[str] = None


@dataclass
class TemplateListResponse:
    """Template list response."""

    templates: List[Template]
    next_cursor: Optional[str] = None
    has_more: bool = False


@dataclass
class CreateTemplateRequest:
    """Create template request."""

    name: str
    subject: str
    html: Optional[str] = None
    text: Optional[str] = None
    is_react: Optional[bool] = None
    react_source: Optional[str] = None


@dataclass
class UpdateTemplateRequest:
    """Update template request."""

    id: str
    name: Optional[str] = None
    subject: Optional[str] = None
    html: Optional[str] = None
    text: Optional[str] = None
    react_source: Optional[str] = None
    create_version: Optional[bool] = None


# Audience types

@dataclass
class Audience:
    """Audience."""

    id: str
    name: str
    contact_count: int
    segment_count: int
    topic_count: int
    created_at: str
    updated_at: str
    description: Optional[str] = None


@dataclass
class AudienceListResponse:
    """Audience list response."""

    audiences: List[Audience]
    next_cursor: Optional[str] = None


@dataclass
class CreateAudienceRequest:
    """Create audience request."""

    name: str
    description: Optional[str] = None


@dataclass
class Contact:
    """Contact."""

    id: str
    email: str
    subscribed: bool
    created_at: str
    updated_at: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    custom_fields: Optional[Dict[str, Any]] = None


@dataclass
class ContactListResponse:
    """Contact list response."""

    contacts: List[Contact]
    next_cursor: Optional[str] = None


@dataclass
class AddContactRequest:
    """Add contact request."""

    email: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    custom_fields: Optional[Dict[str, Any]] = None


@dataclass
class AddContactsBulkRequest:
    """Add contacts bulk request."""

    contacts: List[AddContactRequest]


@dataclass
class AddContactsBulkResponse:
    """Add contacts bulk response."""

    created: int
    failed: int
    contacts: List[Contact]
    errors: List[Dict[str, str]]


@dataclass
class RemoveContactsRequest:
    """Remove contacts request."""

    emails: List[str]


# Webhook types

@dataclass
class Webhook:
    """Webhook."""

    id: str
    name: str
    url: str
    enabled: bool
    events: List[str]
    delivery_count: int
    created_at: str


@dataclass
class WebhookListResponse:
    """Webhook list response."""

    webhooks: List[Webhook]


@dataclass
class CreateWebhookRequest:
    """Create webhook request."""

    name: str
    url: str
    events: Optional[List[str]] = None


@dataclass
class UpdateWebhookRequest:
    """Update webhook request."""

    id: str
    name: Optional[str] = None
    url: Optional[str] = None
    events: Optional[List[str]] = None
    enabled: Optional[bool] = None


# Validation types

RiskLevel = Literal["low", "medium", "high", "critical"]


@dataclass
class EmailValidationChecks:
    """Email validation checks."""

    format: bool
    smtp: bool
    disposable: bool
    free_provider: bool
    role_account: bool


@dataclass
class EmailValidationResult:
    """Email validation result."""

    email: str
    is_valid: bool
    score: int
    checks: EmailValidationChecks
    risk: RiskLevel
    suggestions: Optional[List[str]] = None


@dataclass
class ValidationResponse:
    """Email validation response."""

    valid: bool
    details: EmailValidationResult


@dataclass
class BatchValidationSummary:
    """Batch validation summary."""

    total: int
    valid: int
    invalid: int


@dataclass
class BatchValidationResponse:
    """Batch validation response."""

    results: List[ValidationResponse]
    summary: BatchValidationSummary


# List parameters

@dataclass
class ListParams:
    """List query parameters."""

    limit: Optional[int] = None
    cursor: Optional[str] = None


@dataclass
class ContactListParams(ListParams):
    """Contact list query parameters."""

    subscribed: Optional[bool] = None
    search: Optional[str] = None
