"""Global fixtures for BM Dashboard integration."""
import pytest

# Ye fixture test environment ko custom components load karne ki permission deta hai
@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable custom integrations in Home Assistant tests."""
    yield