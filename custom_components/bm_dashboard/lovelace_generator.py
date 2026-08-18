import os
import logging

_LOGGER = logging.getLogger(__name__)

# FIX: Yahan 'entry' pass kiya taaki hum UI ka data use kar sakein
async def generate_dashboard_file(hass, entry, url_path):
    """Generate YAML using user-selected entities from the UI."""
    file_name = f"bm_dashboard_{url_path}.yaml"
    file_path = hass.config.path(file_name)

    # UI se select kiye gaye lights aur switches get karna
    selected_lights = entry.options.get("selected_lights", entry.data.get("selected_lights", []))
    selected_switches = entry.options.get("selected_switches", entry.data.get("selected_switches", []))

    yaml_lines = [
        "title: Custom BM Dashboard",
        "views:",
        "  - title: Home",
        "    path: home",
        "    icon: mdi:home-lightning-bolt",
        "    cards:",
        "      - type: custom:bubble-card",
        "        card_type: separator",
        "        name: My Selected Devices",
        "        icon: mdi:devices",
        "      - type: vertical-stack",
        "        cards:"
    ]

    for light in selected_lights:
        yaml_lines.extend([
            "          - type: custom:mushroom-light-card",
            f"            entity: {light}",
            "            show_brightness_control: true",
            "            show_color_control: true",
            "            layout: horizontal"
        ])

    for switch in selected_switches:
        yaml_lines.extend([
            "          - type: custom:mushroom-entity-card",
            f"            entity: {switch}",
            "            layout: horizontal"
        ])

    if not selected_lights and not selected_switches:
        yaml_lines.extend([
            "          - type: markdown",
            "            content: 'Please select devices from the Integration Settings!'"
        ])

    yaml_content = "\n".join(yaml_lines)

    def write_file():
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(yaml_content)

    await hass.async_add_executor_job(write_file)
    _LOGGER.info("Custom Dashboard generation complete!")