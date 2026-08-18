"""The Bubble Mushroom Dashboard setup."""
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from .const import DOMAIN

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up BM Dashboard from a config entry."""
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = entry.data

    # User ne config flow mein jo naam diya tha, wo yahan se lenge
    dashboard_title = entry.data.get("dashboard_name", "My BM Dash")
    url_path = dashboard_title.lower().replace(" ", "-")

    # Home Assistant ki sidebar mein naya Lovelace dashboard register karna
    hass.components.frontend.async_register_built_in_panel(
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

    # Ye batata hai ki hamare paas sensor aur switch platforms bhi hain
    PLATFORMS = ["sensor", "switch"]
    
    # In dono platforms ko initialize karna
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    # Background task start karna jo dashboard file generate karega
    await generate_dashboard_file(hass, url_path)

    return True

    async def handle_regenerate(call):
        url_path = call.data.get("url_path")
        await generate_dashboard_file(hass, url_path)

    hass.services.async_register(DOMAIN, "regenerate_dashboard", handle_regenerate)

async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload the integration and remove the dashboard."""
    dashboard_title = entry.data.get("dashboard_name", "My BM Dash")
    url_path = dashboard_title.lower().replace(" ", "-")
    
    hass.components.frontend.async_remove_panel(url_path)
    hass.data[DOMAIN].pop(entry.entry_id)
    return True