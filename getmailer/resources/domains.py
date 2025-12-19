"""Domain resource."""

from typing import TYPE_CHECKING, Any, Dict, List, Optional

from getmailer.models import Domain, DnsRecord

if TYPE_CHECKING:
    from getmailer.client import GetMailer


class DomainsResource:
    """
    Domain management for email sending.

    Example:
        # Add a domain
        domain = client.domains.add("example.com")
        print(f"DNS records to configure: {domain.dns_records}")

        # Verify domain
        result = client.domains.verify(domain.id)
    """

    def __init__(self, client: "GetMailer"):
        self._client = client

    def add(self, domain: str) -> Domain:
        """
        Add a domain for email sending.

        Args:
            domain: Domain name (e.g., "example.com")

        Returns:
            Domain object with DNS records to configure
        """
        response = self._client._request("POST", "/api/domains", json={"domain": domain})
        return Domain.model_validate(response.get("domain", response))

    def get(self, domain_id: str) -> Domain:
        """
        Get domain by ID.

        Args:
            domain_id: Domain ID

        Returns:
            Domain object
        """
        response = self._client._request("GET", f"/api/domains/{domain_id}")
        return Domain.model_validate(response.get("domain", response))

    def list(self) -> List[Domain]:
        """
        List all domains.

        Returns:
            List of Domain objects
        """
        response = self._client._request("GET", "/api/domains")
        return [Domain.model_validate(d) for d in response.get("domains", [])]

    def verify(self, domain_id: str) -> Dict[str, Any]:
        """
        Verify domain DNS configuration.

        Args:
            domain_id: Domain ID

        Returns:
            Verification result with status
        """
        response = self._client._request(
            "POST", "/api/domains/verify", json={"id": domain_id}
        )
        return {
            "domain": Domain.model_validate(response.get("domain", {})),
            "verified": response.get("verified", False),
        }

    def delete(self, domain_id: str) -> bool:
        """
        Delete a domain.

        Args:
            domain_id: Domain ID

        Returns:
            True if deleted successfully
        """
        response = self._client._request("DELETE", f"/api/domains?id={domain_id}")
        return response.get("success", False)

    def get_dns_records(self, domain: str) -> List[DnsRecord]:
        """
        Get DNS records for a domain.

        Args:
            domain: Domain name

        Returns:
            List of DNS records to configure
        """
        response = self._client._request("GET", f"/api/domains/{domain}/dns")
        return [DnsRecord.model_validate(r) for r in response.get("records", [])]

    def verify_dns(self, domain: str) -> Dict[str, Any]:
        """
        Verify DNS configuration for a domain.

        Args:
            domain: Domain name

        Returns:
            Dict with verification results for each record type
        """
        return self._client._request("GET", f"/api/domains/{domain}/dns/verify")
