"""Test BM Dashboard setup and unload processes."""
from pytest_homeassistant_custom_component.common import MockConfigEntry
from custom_components.bm_dashboard.const import DOMAIN

async def test_setup_and_unload_entry(hass):
    """Test setting up and removing the integration."""
    entry = MockConfigEntry(domain=DOMAIN, data={"dashboard_name": "BM Dash"})
    entry.add_to_hass(hass)

    # Setup test
    assert await hass.config_entries.async_setup(entry.entry_id) is True
    await hass.async_block_till_done()

    # Unload test (Delete integration)
    assert await hass.config_entries.async_unload(entry.entry_id) is True
    await hass.async_block_till_done()