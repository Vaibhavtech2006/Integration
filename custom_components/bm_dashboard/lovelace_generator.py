import os
import logging

_LOGGER = logging.getLogger(__name__)

async def generate_dashboard_file(hass, url_path):
    """Automatically scan entities and generate Mushroom/Bubble YAML."""
    
    file_name = f"bm_dashboard_{url_path}.yaml"
    file_path = hass.config.path(file_name)
    
    _LOGGER.info(f"Auto-generating dashboard at {file_path}")

    # 1. HA se saare Lights aur Switches scan karna
    all_lights = hass.states.async_entity_ids("light")
    all_switches = hass.states.async_entity_ids("switch")

    # 2. YAML file ka structure automatically likhna
    yaml_lines = [
        "title: Auto-Generated BM Dashboard",
        "views:",
        "  - title: Home",
        "    path: home",
        "    icon: mdi:home-lightning-bolt",
        "    cards:",
        "      # HEADER (Bubble Card Separator)",
        "      - type: custom:bubble-card",
        "        card_type: separator",
        "        name: Auto-Detected Devices",
        "        icon: mdi:devices",
        "      # DEVICE LIST (Vertical Stack for Mushroom)",
        "      - type: vertical-stack",
        "        cards:"
    ]

    # 3. Har Light ke liye ek Mushroom Card add karna
    for light in all_lights:
        yaml_lines.extend([
            "          - type: custom:mushroom-light-card",
            f"            entity: {light}",
            "            show_brightness_control: true",
            "            show_color_control: true",
            "            layout: horizontal"
        ])

    # 4. Har Switch ke liye ek Mushroom Card add karna
    for switch in all_switches:
        yaml_lines.extend([
            "          - type: custom:mushroom-entity-card",
            f"            entity: {switch}",
            "            layout: horizontal"
        ])

    # Agar koi device nahi mila, toh user ko batana
    if not all_lights and not all_switches:
        yaml_lines.extend([
            "          - type: markdown",
            "            content: 'No lights or switches found in Home Assistant!'"
        ])

    # 5. File ko save karna
    yaml_content = "\n".join(yaml_lines)
    
    def write_file():
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(yaml_content)

    await hass.async_add_executor_job(write_file)
    _LOGGER.info("Dashboard auto-generation complete!")