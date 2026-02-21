from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.helpers import selector
from homeassistant.const import CONF_NAME

DOMAIN = "webasto_solar_charge"

CONF_POWER_SENSOR = "power_sensor"
CONF_MODBUS_HUB = "modbus_hub"
CONF_MODBUS_SLAVE = "modbus_slave"
CONF_REGISTER_ADDR = "register_addr"
CONF_MAX_A = "max_a"
CONF_MIN_A = "min_a"
CONF_PAUSE_A = "pause_a"
CONF_BUFFER_W = "buffer_w"


class ConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is not None:
            return self.async_create_entry(
                title=user_input.get(CONF_NAME, "Webasto Solar Charge"),
                data=user_input,
            )

        schema = vol.Schema(
            {
                vol.Optional(CONF_NAME, default="Webasto Solar Charge"): str,

                vol.Required(CONF_POWER_SENSOR): selector.EntitySelector(
                    selector.EntitySelectorConfig(
                        domain="sensor",
                        device_class="power",
                    )
                ),

                vol.Required(CONF_MODBUS_HUB, default="Webasto_Unite"): str,
                vol.Required(CONF_MODBUS_SLAVE, default=255): vol.Coerce(int),
                vol.Required(CONF_REGISTER_ADDR, default=5004): vol.Coerce(int),

                vol.Required(CONF_MAX_A, default=16): vol.Coerce(int),
                vol.Required(CONF_MIN_A, default=6): vol.Coerce(int),
                vol.Required(CONF_PAUSE_A, default=5): vol.Coerce(int),
                vol.Required(CONF_BUFFER_W, default=25): vol.Coerce(int),
            }
        )

        return self.async_show_form(step_id="user", data_schema=schema)