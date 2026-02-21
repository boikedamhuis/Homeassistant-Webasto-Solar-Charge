from __future__ import annotations

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import WebastoSolarCoordinator

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities):
    coordinator = WebastoSolarCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    hass.data[DOMAIN][entry.entry_id]["coordinator"] = coordinator
    async_add_entities([WebastoSolarModeSwitch(coordinator, entry)], True)

class WebastoSolarModeSwitch(CoordinatorEntity[WebastoSolarCoordinator], SwitchEntity):
    _attr_has_entity_name = True
    _attr_name = "Solar mode"
    _attr_icon = "mdi:solar-power"

    def __init__(self, coordinator: WebastoSolarCoordinator, entry: ConfigEntry):
        super().__init__(coordinator)
        self.entry = entry
        self._attr_unique_id = f"{entry.entry_id}_solar_mode"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="Webasto Solar Charge",
            manufacturer="Community",
            model="Webasto Solar Charge",
        )

    @property
    def is_on(self) -> bool:
        return bool(self.coordinator.data.solar_mode)

    async def async_turn_on(self, **kwargs) -> None:
        self.coordinator.set_solar_mode(True)
        await self.coordinator.async_request_refresh()

    async def async_turn_off(self, **kwargs) -> None:
        self.coordinator.set_solar_mode(False)
        await self.coordinator.async_request_refresh()
