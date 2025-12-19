"""Experiments (A/B testing) resource."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

from getmailer.models import Experiment

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class ExperimentsResource:
    """
    A/B testing experiments.

    Example:
        # Create an experiment
        experiment = client.experiments.create(
            name="Subject Line Test",
            audience_id="aud_xxx",
            metric="OPEN_RATE",
            variants=[
                {"name": "Control", "subject": "Newsletter", "traffic": 0.5},
                {"name": "Variant A", "subject": "Your Weekly Update", "traffic": 0.5},
            ]
        )

        # Get results
        results = client.experiments.get_results(experiment.id)
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def create(
        self,
        name: str,
        audience_id: str,
        metric: str,
        variants: List[Dict[str, Any]],
    ) -> Experiment:
        """
        Create a new A/B test experiment.

        Args:
            name: Experiment name
            audience_id: Target audience ID
            metric: Success metric (OPEN_RATE, CLICK_RATE, CONVERSION_RATE)
            variants: List of variants with name, subject/content, traffic %

        Returns:
            Experiment object
        """
        payload = {
            "name": name,
            "audienceId": audience_id,
            "metric": metric,
            "variants": variants,
        }
        response = self._client._request("POST", "/api/experiments", json=payload)
        return Experiment.model_validate(response.get("experiment", response))

    def get(self, experiment_id: str) -> Experiment:
        """
        Get experiment by ID.

        Args:
            experiment_id: Experiment ID

        Returns:
            Experiment object
        """
        response = self._client._request("GET", f"/api/experiments/{experiment_id}")
        return Experiment.model_validate(response.get("experiment", response))

    def list(self, status: Optional[str] = None) -> List[Experiment]:
        """
        List experiments.

        Args:
            status: Filter by status (DRAFT, RUNNING, COMPLETED)

        Returns:
            List of Experiment objects
        """
        params = {}
        if status:
            params["status"] = status

        response = self._client._request("GET", "/api/experiments", params=params or None)
        return [Experiment.model_validate(e) for e in response.get("experiments", [])]

    def start(self, experiment_id: str) -> Experiment:
        """
        Start an experiment.

        Args:
            experiment_id: Experiment ID

        Returns:
            Updated Experiment object
        """
        response = self._client._request(
            "PUT",
            f"/api/experiments/{experiment_id}",
            json={"action": "start"},
        )
        return Experiment.model_validate(response.get("experiment", response))

    def pause(self, experiment_id: str) -> Experiment:
        """
        Pause an experiment.

        Args:
            experiment_id: Experiment ID

        Returns:
            Updated Experiment object
        """
        response = self._client._request(
            "PUT",
            f"/api/experiments/{experiment_id}",
            json={"action": "pause"},
        )
        return Experiment.model_validate(response.get("experiment", response))

    def end(
        self,
        experiment_id: str,
        winner_id: Optional[str] = None,
    ) -> Experiment:
        """
        End an experiment.

        Args:
            experiment_id: Experiment ID
            winner_id: Optional winner variant ID (auto-select if not provided)

        Returns:
            Updated Experiment object
        """
        payload: Dict[str, Any] = {"action": "end"}
        if winner_id:
            payload["winnerId"] = winner_id

        response = self._client._request(
            "PUT",
            f"/api/experiments/{experiment_id}",
            json=payload,
        )
        return Experiment.model_validate(response.get("experiment", response))

    def get_results(self, experiment_id: str) -> Dict[str, Any]:
        """
        Get experiment results with statistical analysis.

        Args:
            experiment_id: Experiment ID

        Returns:
            Dict with variants performance and statistical significance
        """
        response = self._client._request("GET", f"/api/experiments/{experiment_id}")
        return response.get("results", {})

    def delete(self, experiment_id: str) -> bool:
        """
        Delete an experiment.

        Args:
            experiment_id: Experiment ID

        Returns:
            True if deleted successfully
        """
        response = self._client._request(
            "DELETE", f"/api/experiments/{experiment_id}"
        )
        return response.get("success", False)
