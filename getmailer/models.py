"""GetMailer SDK Data Models."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class EmailStatus(str, Enum):
    """Email delivery status. Auto-generated from @getmailer/constants."""

    QUEUED = "QUEUED"
    PENDING = "PENDING"
    SENT = "SENT"
    DELIVERED = "DELIVERED"
    OPENED = "OPENED"
    CLICKED = "CLICKED"
    BOUNCED = "BOUNCED"
    COMPLAINED = "COMPLAINED"
    FAILED = "FAILED"



class Email(BaseModel):
    """Email message."""

    id: str
    from_email: str = Field(alias="from")
    to: List[str]
    cc: List[str] = []
    bcc: List[str] = []
    reply_to: Optional[str] = Field(None, alias="replyTo")
    subject: str
    status: EmailStatus
    message_id: Optional[str] = Field(None, alias="messageId")
    created_at: datetime = Field(alias="createdAt")
    sent_at: Optional[datetime] = Field(None, alias="sentAt")
    delivered_at: Optional[datetime] = Field(None, alias="deliveredAt")
    opened_at: Optional[datetime] = Field(None, alias="openedAt")

    class Config:
        populate_by_name = True


class EmailEvent(BaseModel):
    """Email event (open, click, bounce, etc.)."""

    id: str
    type: str
    timestamp: datetime
    data: Dict[str, Any] = {}


class DomainStatus(str, Enum):
    """Domain verification status."""

    PENDING = "PENDING"
    VERIFIED = "VERIFIED"
    FAILED = "FAILED"


class DnsRecord(BaseModel):
    """DNS record for domain verification."""

    type: str
    name: str
    value: str
    priority: Optional[int] = None
    ttl: int = 3600


class Domain(BaseModel):
    """Email sending domain."""

    id: str
    name: str = Field(alias="domain")
    status: DomainStatus
    dns_records: List[DnsRecord] = Field(default=[], alias="dnsRecords")
    created_at: datetime = Field(alias="createdAt")
    verified_at: Optional[datetime] = Field(None, alias="verifiedAt")

    class Config:
        populate_by_name = True


class Template(BaseModel):
    """Email template."""

    id: str
    name: str
    subject: str
    html: str
    text: Optional[str] = None
    variables: List[str] = []
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")

    class Config:
        populate_by_name = True


class WebhookEmailEvent(str, Enum):
    """Email webhook event types. Auto-generated from @getmailer/constants."""

    SENT = "SENT"
    DELIVERED = "DELIVERED"
    OPENED = "OPENED"
    CLICKED = "CLICKED"
    BOUNCED = "BOUNCED"
    COMPLAINED = "COMPLAINED"
    FAILED = "FAILED"


class WebhookAutomationEvent(str, Enum):
    """Automation webhook event types. Auto-generated from @getmailer/constants."""

    SEQUENCE_ENROLLED = "sequence.enrolled"
    SEQUENCE_COMPLETED = "sequence.completed"
    SEQUENCE_EXITED = "sequence.exited"
    SEQUENCE_STEP_SENT = "sequence.step.sent"
    SEQUENCE_STEP_SKIPPED = "sequence.step.skipped"
    SEQUENCE_PAUSED = "sequence.paused"
    SEQUENCE_RESUMED = "sequence.resumed"
    TRIGGER_FIRED = "trigger.fired"


# Union type for all webhook events
WebhookEvent = WebhookEmailEvent | WebhookAutomationEvent



class Webhook(BaseModel):
    """Webhook configuration."""

    id: str
    url: str
    events: List[WebhookEvent]
    secret: str
    active: bool = True
    created_at: datetime = Field(alias="createdAt")

    class Config:
        populate_by_name = True


class ApiKey(BaseModel):
    """API key."""

    id: str
    name: str
    preview: str
    created_at: datetime = Field(alias="createdAt")
    last_used_at: Optional[datetime] = Field(None, alias="lastUsedAt")

    class Config:
        populate_by_name = True


class SuppressionReason(str, Enum):
    """Reason for suppression."""

    BOUNCE = "BOUNCE"
    COMPLAINT = "COMPLAINT"
    UNSUBSCRIBE = "UNSUBSCRIBE"
    MANUAL = "MANUAL"


class SuppressionEntry(BaseModel):
    """Suppression list entry."""

    id: str
    email: str
    reason: SuppressionReason
    created_at: datetime = Field(alias="createdAt")

    class Config:
        populate_by_name = True


class Contact(BaseModel):
    """Audience contact."""

    id: str
    email: str
    first_name: Optional[str] = Field(None, alias="firstName")
    last_name: Optional[str] = Field(None, alias="lastName")
    subscribed: bool = True
    custom_fields: Dict[str, Any] = Field(default={}, alias="customFields")
    created_at: datetime = Field(alias="createdAt")
    unsubscribed_at: Optional[datetime] = Field(None, alias="unsubscribedAt")

    class Config:
        populate_by_name = True


class Audience(BaseModel):
    """Contact audience/list."""

    id: str
    name: str
    description: Optional[str] = None
    contact_count: int = Field(0, alias="contactCount")
    created_at: datetime = Field(alias="createdAt")

    class Config:
        populate_by_name = True


class ExperimentStatus(str, Enum):
    """A/B test experiment status."""

    DRAFT = "DRAFT"
    RUNNING = "RUNNING"
    PAUSED = "PAUSED"
    COMPLETED = "COMPLETED"


class ExperimentVariant(BaseModel):
    """Experiment variant."""

    id: str
    name: str
    traffic: float
    subject: Optional[str] = None
    content: Optional[str] = None
    sent: int = 0
    opened: int = 0
    clicked: int = 0


class Experiment(BaseModel):
    """A/B test experiment."""

    id: str
    name: str
    status: ExperimentStatus
    metric: str
    variants: List[ExperimentVariant]
    winner_id: Optional[str] = Field(None, alias="winnerId")
    started_at: Optional[datetime] = Field(None, alias="startedAt")
    completed_at: Optional[datetime] = Field(None, alias="completedAt")
    created_at: datetime = Field(alias="createdAt")

    class Config:
        populate_by_name = True


class ValidationDetails(BaseModel):
    """Email validation details."""

    format_valid: bool = Field(alias="formatValid")
    mx_valid: bool = Field(alias="mxValid")
    disposable: bool
    role_account: bool = Field(alias="roleAccount")
    free_provider: bool = Field(alias="freeProvider")

    class Config:
        populate_by_name = True


class ValidationResult(BaseModel):
    """Email validation result."""

    email: str
    valid: bool
    score: int
    reason: Optional[str] = None
    details: ValidationDetails


class HealthCheck(BaseModel):
    """Individual health check result."""

    name: str
    status: str
    latency: Optional[int] = None
    message: Optional[str] = None


class HealthStatus(BaseModel):
    """System health status."""

    status: str
    checks: List[HealthCheck]
    timestamp: datetime


class EmailMetrics(BaseModel):
    """Email delivery metrics."""

    sent: int
    delivered: int
    bounced: int
    delivery_rate: float = Field(alias="deliveryRate")
    bounce_rate: float = Field(alias="bounceRate")

    class Config:
        populate_by_name = True


class QueueMetrics(BaseModel):
    """Queue metrics."""

    pending: int
    processing: int
    failed: int


class ReputationMetrics(BaseModel):
    """Reputation metrics."""

    score: int
    trend: str


class SystemMetrics(BaseModel):
    """System metrics."""

    email: EmailMetrics
    queue: QueueMetrics
    reputation: ReputationMetrics
