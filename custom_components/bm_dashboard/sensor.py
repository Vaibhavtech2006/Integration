"""Sensor platform for BM Dashboard."""
from homeassistant.components.sensor import SensorEntity
from homeassistant.core import HomeAssistant
from .const import DOMAIN

async def async_setup_entry(hass: HomeAssistant, entry, async_add_entities):
    """Set up the sensor platform."""
    # HA ko batana ki ye naya sensor register karna hai
    async_add_entities([BMDashboardStatsSensor(hass, entry)])

class BMDashboardStatsSensor(SensorEntity):
    """Representation of a BM Dashboard Stats Sensor."""

    def __init__(self, hass: HomeAssistant, entry):
        """Initialize the sensor."""
        self._hass = hass
        dashboard_name = entry.data.get("dashboard_name", "BM Dash")
        
        self._attr_name = f"{dashboard_name} Device Count"
        self._attr_unique_id = f"bm_dash_count_{entry.entry_id}"
        self._attr_icon = "mdi:chart-box"

    @property
    def native_value(self):
        """Return the state of the sensor (Total Lights + Switches)."""
        # Home assistant se saari lights aur switches ka count lena
        lights_count = len(self._hass.states.async_entity_ids("light"))
        switches_count = len(self._hass.states.async_entity_ids("switch"))
        
        return lights_count + switches_count