"""Test the Bubble Mushroom Dashboard config flow."""
from unittest.mock import patch
from homeassistant import config_entries, setup
from custom_components.bm_dashboard.const import DOMAIN

async def test_form_shows_up(hass):
    """Test we get the form when setting up the integration."""
    await setup.async_setup_component(hass, "persistent_notification", {})
    
    # Fake user click on "Add Integration"
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    
    # Check if the form actually showed up
    assert result["type"] == "form"
    assert result["step_id"] == "user"

async def test_form_creates_entry(hass):
    """Test that submitting the form creates an entry."""
    with patch(
        "custom_components.bm_dashboard.async_setup_entry",
        return_value=True,
    ) as mock_setup_entry:
        
        # User ne form mein dashboard ka naam daal kar submit kiya
        result = await hass.config_entries.flow.async_init(
            DOMAIN,
            context={"source": config_entries.SOURCE_USER},
            data={"dashboard_name": "My Smart Dash"},
        )

        # Check karo ki setup successful hua aur naam save ho gaya
        assert result["type"] == "create_entry"
        assert result["title"] == "My Smart Dash"
        assert len(mock_setup_entry.mock_calls) == 1