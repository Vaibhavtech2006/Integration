"""Config flow for BM Dashboard."""
import voluptuous as vol

# Ye line missing hone ki wajah se error aa raha tha!
from homeassistant import config_entries 
from homeassistant.core import callback

from .const import DOMAIN

class BMDashboardConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for BM Dashboard."""

    VERSION = 1

    async def async_step_user(self, user_input=None):
        """Handle the initial step."""
        errors = {}

        if user_input is not None:
            return self.async_create_entry(
                title=user_input["dashboard_name"], 
                data=user_input
            )

        data_schema = vol.Schema({
            vol.Required("dashboard_name", default="My Smart Dash"): str
        })

        return self.async_show_form(
            step_id="user", data_schema=data_schema, errors=errors
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        """Get the options flow for this handler."""
        # Check if options_flow.py exists, otherwise this will cause another error.
        # If you haven't created options_flow.py yet, delete this whole async_get_options_flow block.
        from .options_flow import BMDashboardOptionsFlowHandler
        return BMDashboardOptionsFlowHandler(config_entry)