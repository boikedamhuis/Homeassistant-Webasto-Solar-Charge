from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import timedelta

from homeassistant.core import HomeAssistant
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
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
    DEFAULT_ALLOWED_CP_STATES,
)

_LOGGER = logging.getLogger(__name__)

@dataclass
class WebastoSolarData:
    target_a: int | None = None
    last_net_w: float | None = None
    last_surplus_w: float | None = None
    last_cp_state: int | None = None
    solar_mode: bool = False

class WebastoSolarCoordinator(DataUpdateCoordinator[WebastoSolarData]):
    def __init__(self, hass: HomeAssistant, entry):
        self.hass = hass
        self.entry = entry
        self.data = WebastoSolarData()
        seconds = int(self._get(CONF_UPDATE_SECONDS))
        super().__init__(
            hass,
            _LOGGER,
            name="webasto_solar_charge",
            update_interval=timedelta(seconds=seconds),
        )

    def _get(self, key, default=None):
        if key in self.entry.options:
            return self.entry.options.get(key, default)
        return self.entry.data.get(key, default)

    def set_solar_mode(self, enabled: bool) -> None:
        self.data.solar_mode = enabled
        self.async_set_updated_data(self.data)

    async def _async_update_data(self) -> WebastoSolarData:
        net_entity = self._get(CONF_NET_POWER_ENTITY)
        cp_entity = self._get(CONF_CP_STATE_ENTITY)

        net_state = self.hass.states.get(net_entity)
        net_w = self._to_float(net_state.state if net_state else None)
        surplus_w = max(0.0, -net_w) if net_w is not None and net_w < 0 else 0.0

        cp_state = None
        if cp_entity:
            cp_state_state = self.hass.states.get(cp_entity)
            cp_state = self._to_int(cp_state_state.state if cp_state_state else None)

        target_a = self._compute_target(surplus_w)

        self.data.last_net_w = net_w
        self.data.last_surplus_w = surplus_w
        self.data.last_cp_state = cp_state
        self.data.target_a = target_a

        allowed = True
        if cp_entity and cp_state is not None:
            allowed = cp_state in DEFAULT_ALLOWED_CP_STATES

        if allowed and target_a is not None:
            await self._write_current_limit(target_a)

        return self.data

    def _compute_target(self, surplus_w: float) -> int:
        buffer_w = int(self._get(CONF_BUFFER_W))
        min_a = int(self._get(CONF_MIN_A))
        pause_a = int(self._get(CONF_PAUSE_A))
        max_a = int(self._get(CONF_MAX_A))

        if not self.data.solar_mode:
            return max_a

        usable = surplus_w - float(buffer_w)
        if usable < (min_a * 230):
            return pause_a

        computed = int(usable // 230)
        if computed > max_a:
            return max_a
        if computed < min_a:
            return min_a
        return computed

    async def _write_current_limit(self, amps: int) -> None:
        hub = str(self._get(CONF_MODBUS_HUB))
        slave = int(self._get(CONF_MODBUS_SLAVE))
        address = int(self._get(CONF_MODBUS_ADDRESS))

        data = {
            "hub": hub,
            "slave": slave,
            "address": address,
            "value": [int(amps)],
        }

        try:
            await self.hass.services.async_call(
                "modbus",
                "write_register",
                data,
                blocking=True,
            )
        except Exception as exc:
            _LOGGER.warning("Modbus write_register failed: %s", exc)

    @staticmethod
    def _to_float(value):
        try:
            if value is None:
                return None
            return float(str(value).replace(",", "."))
        except Exception:
            return None

    @staticmethod
    def _to_int(value):
        try:
            if value is None:
                return None
            return int(float(str(value).replace(",", ".")))
        except Exception:
            return None
