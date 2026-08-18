# custom_components/bm_dashboard/lovelace_generator.py
import yaml
import os
from .scanner import get_all_lights
from homeassistant.core import HomeAssistant

async def generate_dashboard_file(hass: HomeAssistant, url_path: str):
    """Creates the actual YAML file for the dashboard."""
    
    # Scanner se saari lights mangwao
    lights = get_all_lights(hass)
    
    # Mushroom cards banate hain
    cards = []
    for light in lights:
        cards.append({
            "type": "custom:mushroom-light-card",
            "entity": light["entity_id"],
            "name": light["name"],
            "layout": "horizontal"
        })

    # Ek final Lovelace configuration structure banate hain
    dashboard_config = {
        "title": "Auto Generated BM Dashboard",
        "views": [
            {
                "title": "Home",
                "icon": "mdi:home",
                "cards": [
                    {
                        "type": "custom:bubble-card",
                        "card_type": "pop-up",
                        "hash": "#lights",
                        "name": "All Lights",
                        "cards": cards
                    }
                ]
            }
        ]
    }

    # Configuration ko YAML file mein save karna
    file_path = hass.config.path(f"bm_dashboard_{url_path}.yaml")
    
    # File writing async/await block mein honi chahiye taaki system hang na ho
    def write_yaml():
        with open(file_path, 'w') as outfile:
            yaml.dump(dashboard_config, outfile, default_flow_style=False)
            
    await hass.async_add_executor_job(write_yaml)
def generate_light_card(entity_id, name):
    """Generates a Mushroom Light Card configuration."""
    return {
        "type": "custom:mushroom-light-card",
        "entity": entity_id,
        "name": name,
        "icon": "mdi:lightbulb",
        "show_brightness_control": True,
        "show_color_control": True,
        "layout": "horizontal"
    }

def generate_bubble_popup(room_name, entities):
    """Generates a Bubble Card Pop-up with multiple Mushroom cards inside."""
    cards = []
    for entity in entities:
        if entity.startswith("light."):
            cards.append(generate_light_card(entity, "Room Light"))
            
    return {
        "type": "custom:bubble-card",
        "card_type": "pop-up",
        "hash": f"#{room_name.lower()}",
        "name": room_name,
        "icon": "mdi:sofa",
        "cards": cards
    }