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
            if "selected_lights" not in user_input:
                user_input["selected_lights"] = []
            if "selected_switches" not in user_input:
                user_input["selected_switches"] = []
                
            return self.async_create_entry(
                title=user_input["dashboard_name"], 
                data=user_input
            )

        data_schema = vol.Schema({
            vol.Required("dashboard_name", default="My Custom Dash"): str,
            
            vol.Optional("selected_lights"): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="light", multiple=True)
            ),
            
            vol.Optional("selected_switches"): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="switch", multiple=True)
            ),
        })

        return self.async_show_form(
            step_id="user", data_schema=data_schema, errors=errors
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Get the options flow."""
        return BMDashboardOptionsFlowHandler(config_entry)


class BMDashboardOptionsFlowHandler(config_entries.OptionsFlow):
    """Handle options flow."""

    def __init__(self, config_entry):
        # THE FIX: Changed to _config_entry (with underscore)
        self._config_entry = config_entry

    async def async_step_init(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        # THE FIX: Getting data using the new _config_entry variable
        options_schema = vol.Schema({
            vol.Optional(
                "selected_lights", 
                default=self._config_entry.options.get(
                    "selected_lights", self._config_entry.data.get("selected_lights", [])
                )
            ): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="light", multiple=True)
            ),
            vol.Optional(
                "selected_switches", 
                default=self._config_entry.options.get(
                    "selected_switches", self._config_entry.data.get("selected_switches", [])
                )
            ): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="switch", multiple=True)
            ),
        })

        return self.async_show_form(step_id="init", data_schema=options_schema)