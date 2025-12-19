"""Basic tests for the GetMailer SDK."""

import pytest

from getmailer import GetMailer, ValidationError


def test_client_requires_api_key():
    """Test that API key is required."""
    with pytest.raises(ValidationError, match="API key is required"):
        GetMailer(api_key="")


def test_client_validates_api_key_format():
    """Test that API key must start with gm_."""
    with pytest.raises(ValidationError, match='Invalid API key format'):
        GetMailer(api_key="invalid_key")


def test_client_accepts_valid_api_key():
    """Test that valid API key is accepted."""
    client = GetMailer(api_key="gm_test_key")
    assert client.api_key == "gm_test_key"
    assert client.base_url == "https://api.getmailer.com"
    assert client.timeout == 30.0
    assert client.max_retries == 3
    assert client.debug is False


def test_client_accepts_custom_config():
    """Test that custom configuration is accepted."""
    client = GetMailer(
        api_key="gm_test_key",
        base_url="https://custom.api.com",
        timeout=60.0,
        max_retries=5,
        debug=True,
    )
    assert client.base_url == "https://custom.api.com"
    assert client.timeout == 60.0
    assert client.max_retries == 5
    assert client.debug is True


def test_client_has_resource_properties():
    """Test that client has all resource properties."""
    client = GetMailer(api_key="gm_test_key")
    assert hasattr(client, "emails")
    assert hasattr(client, "domains")
    assert hasattr(client, "templates")
    assert hasattr(client, "audiences")
    assert hasattr(client, "webhooks")
    assert hasattr(client, "validation")


@pytest.mark.asyncio
async def test_async_client_accepts_valid_api_key():
    """Test that async client accepts valid API key."""
    from getmailer import AsyncGetMailer

    async with AsyncGetMailer(api_key="gm_test_key") as client:
        assert client.api_key == "gm_test_key"
        assert client.base_url == "https://api.getmailer.com"


@pytest.mark.asyncio
async def test_async_client_has_resource_properties():
    """Test that async client has all resource properties."""
    from getmailer import AsyncGetMailer

    async with AsyncGetMailer(api_key="gm_test_key") as client:
        assert hasattr(client, "emails")
        assert hasattr(client, "domains")
        assert hasattr(client, "templates")
        assert hasattr(client, "audiences")
        assert hasattr(client, "webhooks")
        assert hasattr(client, "validation")
