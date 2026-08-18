"""Test BM Dashboard sensor."""
from pytest_homeassistant_custom_component.common import MockConfigEntry
from custom_components.bm_dashboard.const import DOMAIN

async def test_sensor_count(hass):
    """Test if sensor accurately counts lights and switches."""
    entry = MockConfigEntry(domain=DOMAIN, data={"dashboard_name": "Test Dash"})
    entry.add_to_hass(hass)

    # System mein kuch fake devices add karte hain
    hass.states.async_set("light.living_room", "on")
    hass.states.async_set("switch.tv", "off")

    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    # Sensor ki state get karte hain
    state = hass.states.get("sensor.test_dash_device_count")
    
    assert state is not None
    assert state.state == "2" # 1 Light + 1 Switch = 2