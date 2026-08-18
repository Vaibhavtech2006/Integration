"""The Bubble Mushroom Dashboard setup."""
import logging
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.components.frontend import async_register_built_in_panel, async_remove_panel
from .lovelace_generator import generate_dashboard_file

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)
PLATFORMS = ["sensor", "switch"]

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up BM Dashboard from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data

    dashboard_title = entry.data.get("dashboard_name", "My BM Dash")
    url_path = dashboard_title.lower().replace(" ", "-")

    # FIX: Shield against "Overwriting panel" crash
    try:
        async_register_built_in_panel(
            hass,
            component_name="lovelace",
            sidebar_title=dashboard_title,
            sidebar_icon="mdi:view-dashboard-variant-outline",
            frontend_url_path=url_path,
            config={
                "mode": "yaml",
                "filename": hass.config.path(f"bm_dashboard_{url_path}.yaml")
            },
            require_admin=False,
        )
    except ValueError:
        _LOGGER.warning(f"Panel {url_path} already exists. Skipping registration.")

    await generate_dashboard_file(hass, entry, url_path)
    # Platforms (Sensor, Switch) ko load karna
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload the integration and remove the dashboard."""
    dashboard_title = entry.data.get("dashboard_name", "My BM Dash")
    url_path = dashboard_title.lower().replace(" ", "-")
    
    try:
        async_remove_panel(hass, url_path)
    except ValueError:
        pass # Ignore if panel doesn't exist
    
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)

    return unload_ok