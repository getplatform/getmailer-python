"""GetMailer SDK Resources."""

from getmailer.resources.emails import EmailsResource
from getmailer.resources.domains import DomainsResource
from getmailer.resources.templates import TemplatesResource
from getmailer.resources.webhooks import WebhooksResource
from getmailer.resources.suppression import SuppressionResource
from getmailer.resources.keys import KeysResource
from getmailer.resources.audiences import AudiencesResource
from getmailer.resources.experiments import ExperimentsResource
from getmailer.resources.validation import ValidationResource
from getmailer.resources.monitoring import MonitoringResource

__all__ = [
    "EmailsResource",
    "DomainsResource",
    "TemplatesResource",
    "WebhooksResource",
    "SuppressionResource",
    "KeysResource",
    "AudiencesResource",
    "ExperimentsResource",
    "ValidationResource",
    "MonitoringResource",
]
