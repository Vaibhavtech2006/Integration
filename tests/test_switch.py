"""Test BM Dashboard switch."""
from homeassistant.components.switch import DOMAIN as SWITCH_DOMAIN
from homeassistant.const import SERVICE_TURN_ON, SERVICE_TURN_OFF, ATTR_ENTITY_ID
from pytest_homeassistant_custom_component.common import MockConfigEntry
from custom_components.bm_dashboard.const import DOMAIN

async def test_switch_toggle(hass):
    """Test turning the edit mode switch on and off."""
    entry = MockConfigEntry(domain=DOMAIN, data={"dashboard_name": "Test Dash"})
    entry.add_to_hass(hass)

    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    entity_id = "switch.test_dash_edit_mode"
    
    # By default off hona chahiye
    state = hass.states.get(entity_id)
    assert state is not None
    assert state.state == "off"

    # Turn ON test
    await hass.services.async_call(
        SWITCH_DOMAIN, SERVICE_TURN_ON, {ATTR_ENTITY_ID: entity_id}, blocking=True
    )
    assert hass.states.get(entity_id).state == "on"

    # Turn OFF test
    await hass.services.async_call(
        SWITCH_DOMAIN, SERVICE_TURN_OFF, {ATTR_ENTITY_ID: entity_id}, blocking=True
    )
    assert hass.states.get(entity_id).state == "off"