"""Switch platform for BM Dashboard."""
from homeassistant.components.switch import SwitchEntity
from homeassistant.core import HomeAssistant
from .const import DOMAIN

async def async_setup_entry(hass: HomeAssistant, entry, async_add_entities):
    """Set up the switch platform."""
    async_add_entities([BMEditModeSwitch(entry)])

class BMEditModeSwitch(SwitchEntity):
    """Representation of an Edit Mode Switch."""

    def __init__(self, entry):
        """Initialize the switch."""
        dashboard_name = entry.data.get("dashboard_name", "BM Dash")
        
        self._attr_name = f"{dashboard_name} Edit Mode"
        self._attr_unique_id = f"bm_dash_edit_{entry.entry_id}"
        self._attr_icon = "mdi:pencil-outline"
        self._is_on = False

    @property
    def is_on(self):
        """Return true if switch is on."""
        return self._is_on

    async def async_turn_on(self, **kwargs):
        """Turn the switch on."""
        self._is_on = True
        self.async_write_ha_state()
        # Yahan aap apna code call kar sakte ho jo Lovelace YAML mein 'edit_mode: true' likh de

    async def async_turn_off(self, **kwargs):
        """Turn the switch off."""
        self._is_on = False
        self.async_write_ha_state()
        # Yahan Lovelace YAML se 'edit_mode' remove karne ka logic aayega