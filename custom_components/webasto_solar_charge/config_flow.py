from __future__ import annotations

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import (
    DOMAIN,
    CONF_NET_POWER_ENTITY,
    CONF_CP_STATE_ENTITY,
    CONF_MODBUS_HUB,
    CONF_MODBUS_SLAVE,
    CONF_MODBUS_ADDRESS,
    CONF_UPDATE_SECONDS,
    CONF_BUFFER_W,
    CONF_MIN_A,
    CONF_PAUSE_A,
    CONF_MAX_A,
    DEFAULT_UPDATE_SECONDS,
    DEFAULT_BUFFER_W,
    DEFAULT_MIN_A,
    DEFAULT_PAUSE_A,
    DEFAULT_MAX_A,
)

class WebastoSolarChargeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input=None):
        if user_input is None:
            schema = vol.Schema(
                {
                    vol.Required(CONF_NET_POWER_ENTITY): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Optional(CONF_CP_STATE_ENTITY): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Required(CONF_MODBUS_HUB): vol.Coerce(str),
                    vol.Required(CONF_MODBUS_SLAVE, default=255): vol.Coerce(int),
                    vol.Required(CONF_MODBUS_ADDRESS, default=5004): vol.Coerce(int),
                    vol.Required(CONF_UPDATE_SECONDS, default=DEFAULT_UPDATE_SECONDS): vol.Coerce(int),
                    vol.Required(CONF_BUFFER_W, default=DEFAULT_BUFFER_W): vol.Coerce(int),
                    vol.Required(CONF_MIN_A, default=DEFAULT_MIN_A): vol.Coerce(int),
                    vol.Required(CONF_PAUSE_A, default=DEFAULT_PAUSE_A): vol.Coerce(int),
                    vol.Required(CONF_MAX_A, default=DEFAULT_MAX_A): vol.Coerce(int),
                }
            )
            return self.async_show_form(step_id="user", data_schema=schema)

        await self.async_set_unique_id(
            f"{DOMAIN}:{user_input[CONF_MODBUS_HUB]}:{user_input[CONF_MODBUS_SLAVE]}:{user_input[CONF_MODBUS_ADDRESS]}"
        )
        self._abort_if_unique_id_configured()

        return self.async_create_entry(title="Webasto Solar Charge", data=user_input)

    @staticmethod
    @callback
    def async_get_options_flow(config_entry):
        return WebastoSolarChargeOptionsFlow(config_entry)

class WebastoSolarChargeOptionsFlow(config_entries.OptionsFlow):
    def __init__(self, config_entry):
        self.config_entry = config_entry

    async def async_step_init(self, user_input=None):
        if user_input is None:
            data = self.config_entry.data
            options = self.config_entry.options
            schema = vol.Schema(
                {
                    vol.Required(CONF_NET_POWER_ENTITY, default=options.get(CONF_NET_POWER_ENTITY, data.get(CONF_NET_POWER_ENTITY))): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Optional(CONF_CP_STATE_ENTITY, default=options.get(CONF_CP_STATE_ENTITY, data.get(CONF_CP_STATE_ENTITY))): selector.EntitySelector(
                        selector.EntitySelectorConfig(domain="sensor")
                    ),
                    vol.Required(CONF_MODBUS_HUB, default=options.get(CONF_MODBUS_HUB, data.get(CONF_MODBUS_HUB))): vol.Coerce(str),
                    vol.Required(CONF_MODBUS_SLAVE, default=options.get(CONF_MODBUS_SLAVE, data.get(CONF_MODBUS_SLAVE, 255))): vol.Coerce(int),
                    vol.Required(CONF_MODBUS_ADDRESS, default=options.get(CONF_MODBUS_ADDRESS, data.get(CONF_MODBUS_ADDRESS, 5004))): vol.Coerce(int),
                    vol.Required(CONF_UPDATE_SECONDS, default=options.get(CONF_UPDATE_SECONDS, data.get(CONF_UPDATE_SECONDS, DEFAULT_UPDATE_SECONDS))): vol.Coerce(int),
                    vol.Required(CONF_BUFFER_W, default=options.get(CONF_BUFFER_W, data.get(CONF_BUFFER_W, DEFAULT_BUFFER_W))): vol.Coerce(int),
                    vol.Required(CONF_MIN_A, default=options.get(CONF_MIN_A, data.get(CONF_MIN_A, DEFAULT_MIN_A))): vol.Coerce(int),
                    vol.Required(CONF_PAUSE_A, default=options.get(CONF_PAUSE_A, data.get(CONF_PAUSE_A, DEFAULT_PAUSE_A))): vol.Coerce(int),
                    vol.Required(CONF_MAX_A, default=options.get(CONF_MAX_A, data.get(CONF_MAX_A, DEFAULT_MAX_A))): vol.Coerce(int),
                }
            )
            return self.async_show_form(step_id="init", data_schema=schema)

        return self.async_create_entry(title="", data=user_input)
