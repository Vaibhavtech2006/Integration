"""Scans Home Assistant for devices to add to the dashboard."""
from homeassistant.core import HomeAssistant

def get_all_lights(hass: HomeAssistant):
    """Find all light entities in Home Assistant."""
    lights = []
    # hass.states.async_all() saare devices ki list deta hai
    for state in hass.states.async_all():
        if state.entity_id.startswith("light."):
            lights.append({
                "entity_id": state.entity_id,
                "name": state.attributes.get("friendly_name", state.entity_id)
            })
    return lights

def get_all_media_players(hass: HomeAssistant):
    """Find all media players."""
    players = []
    for state in hass.states.async_all():
        if state.entity_id.startswith("media_player."):
            players.append({
                "entity_id": state.entity_id,
                "name": state.attributes.get("friendly_name", state.entity_id)
            })
    return players