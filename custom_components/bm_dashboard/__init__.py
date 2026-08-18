"""The Bubble Mushroom Dashboard setup."""
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

# Nayi Import Lines (Ye Fix Hai!)
from homeassistant.components.frontend import async_register_built_in_panel, async_remove_panel

from .const import DOMAIN
# Agar aapne lovelace_generator.py banayi hai, toh use yahan import karein
# from .lovelace_generator import generate_dashboard_file

PLATFORMS = ["sensor", "switch"]

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up BM Dashboard from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data

    dashboard_title = entry.data.get("dashboard_name", "My BM Dash")
    url_path = dashboard_title.lower().replace(" ", "-")

    # FIX: Direct 'hass.components' use karne ke bajaye, imported function use kiya
    async_register_built_in_panel(
        hass,  # hass ko first argument ki tarah pass karna hai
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

    # Agar aapka dashboard generator function hai, toh yahan call hoga
    # await generate_dashboard_file(hass, url_path)

    # Platforms (Sensor, Switch) ko load karna
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    return True

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload the integration and remove the dashboard."""
    dashboard_title = entry.data.get("dashboard_name", "My BM Dash")
    url_path = dashboard_title.lower().replace(" ", "-")
    
    # FIX: Unload karne ka correct tarika
    async_remove_panel(hass, url_path)
    
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id)

    return unload_ok