"""Test the options flow (Settings menu) for BM Dashboard."""
from unittest.mock import patch
from pytest_homeassistant_custom_component.common import MockConfigEntry
from custom_components.bm_dashboard.const import DOMAIN

async def test_options_flow(hass):
    """Test the options flow UI and saving options."""
    # Ek fake integration create karo
    config_entry = MockConfigEntry(
        domain=DOMAIN,
        data={"dashboard_name": "Test Dash"},
        options={"theme": "auto"},
    )
    config_entry.add_to_hass(hass)

    with patch("custom_components.bm_dashboard.async_setup_entry", return_value=True):
        await hass.config_entries.async_setup(config_entry.entry_id)
        
        # Configure button dabane ka simulation
        result = await hass.config_entries.options.async_init(config_entry.entry_id)
        
        assert result["type"] == "form"
        assert result["step_id"] == "init"

        # Theme aur layout change karne ka simulation
        result = await hass.config_entries.options.async_configure(
            result["flow_id"],
            user_input={"theme": "dark", "layout": "sidebar"},
        )
        
        assert result["type"] == "create_entry"
        assert result["data"]["theme"] == "dark"
        assert result["data"]["layout"] == "sidebar"