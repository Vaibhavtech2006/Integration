"""Config flow for BM Dashboard."""
import voluptuous as vol
from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import DOMAIN

class BMDashboardConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for BM Dashboard."""
    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Handle the initial setup form."""
        errors = {}

        if user_input is not None:
            return self.async_create_entry(
                title=user_input["dashboard_name"], 
                data=user_input
            )

        # THE NEW UI: Yahan hum user ko devices select karne ka option de rahe hain
        data_schema = vol.Schema({
            vol.Required("dashboard_name", default="My Custom Dash"): str,
            
            # Lights select karne ka UI Box
            vol.Optional("selected_lights", default=[]): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="light", multiple=True)
            ),
            
            # Switches select karne ka UI Box
            vol.Optional("selected_switches", default=[]): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="switch", multiple=True)
            ),
        })

        return self.async_show_form(
            step_id="user", data_schema=data_schema, errors=errors
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Get the options flow (Settings Gear icon)."""
        return BMDashboardOptionsFlowHandler(config_entry)


class BMDashboardOptionsFlowHandler(config_entries.OptionsFlow):
    """Handle options flow (Allows editing devices after installation)."""

    def __init__(self, config_entry):
        """Initialize options flow."""
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        """Manage the options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        # Settings menu mein wahi purana data pre-filled aayega
        options_schema = vol.Schema({
            vol.Optional(
                "selected_lights", 
                default=self.config_entry.options.get("selected_lights", self.config_entry.data.get("selected_lights", []))
            ): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="light", multiple=True)
            ),
            vol.Optional(
                "selected_switches", 
                default=self.config_entry.options.get("selected_switches", self.config_entry.data.get("selected_switches", []))
            ): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="switch", multiple=True)
            ),
        })

        return self.async_show_form(step_id="init", data_schema=options_schema)