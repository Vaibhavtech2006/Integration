"""Options flow for Bubble Mushroom Dashboard."""
import voluptuous as vol
from homeassistant import config_entries
from .const import DOMAIN

class BMDashboardOptionsFlowHandler(config_entries.OptionsFlow):
    """Handle options menu for the integration."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Initialize options flow."""
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        """Manage the options."""
        if user_input is not None:
            # Jab user settings save karega, toh ye naye options store kar lega
            return self.async_create_entry(title="", data=user_input)

        # Form jisme Theme, Color aur Layout ke options honge
        options_schema = vol.Schema({
            vol.Optional(
                "theme", 
                default=self.config_entry.options.get("theme", "auto")
            ): vol.In(["light", "dark", "auto"]),
            
            vol.Optional(
                "primary_color", 
                default=self.config_entry.options.get("primary_color", "blue")
            ): str,
            
            vol.Optional(
                "layout", 
                default=self.config_entry.options.get("layout", "masonry")
            ): vol.In(["masonry", "sidebar", "panel"]),
        })

        return self.async_show_form(step_id="init", data_schema=options_schema)