"""Monitoring resource."""

from typing import TYPE_CHECKING, Any, Dict

from getmailer.models import HealthStatus, SystemMetrics

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class MonitoringResource:
    """
    System monitoring and health checks.

    Example:
        # Check system health
        health = client.monitoring.health()
        print(f"System status: {health.status}")

        # Get metrics
        metrics = client.monitoring.metrics()
        print(f"Delivery rate: {metrics.email.delivery_rate}")
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def health(self) -> HealthStatus:
        """
        Get system health status.

        Returns:
            HealthStatus with overall status and individual checks
        """
        response = self._client._request("GET", "/api/monitoring", params={"type": "health"})
        return HealthStatus.model_validate(response)

    def metrics(self) -> SystemMetrics:
        """
        Get system metrics.

        Returns:
            SystemMetrics with email, queue, and reputation metrics
        """
        response = self._client._request("GET", "/api/monitoring", params={"type": "metrics"})
        return SystemMetrics.model_validate(response)

    def analytics(
        self,
        type: str = "summary",
        days: int = 30,
    ) -> Dict[str, Any]:
        """
        Get analytics data.

        Args:
            type: "summary" or "daily"
            days: Number of days (for daily)

        Returns:
            Analytics data
        """
        return self._client._request(
            "GET", "/api/analytics", params={"type": type, "days": days}
        )

    def queue_stats(self) -> Dict[str, Any]:
        """
        Get queue statistics.

        Returns:
            Queue statistics by type
        """
        return self._client._request("GET", "/api/monitoring/queues")

    def reputation(self) -> Dict[str, Any]:
        """
        Get reputation metrics.

        Returns:
            Reputation score and factors
        """
        return self._client._request("GET", "/api/reputation")
