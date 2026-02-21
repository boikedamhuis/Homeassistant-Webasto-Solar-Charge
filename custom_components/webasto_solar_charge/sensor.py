from __future__ import annotations

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity import DeviceInfo
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import WebastoSolarCoordinator

async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities):
    coordinator: WebastoSolarCoordinator = hass.data[DOMAIN][entry.entry_id]["coordinator"]
    async_add_entities([WebastoTargetCurrentSensor(coordinator, entry)], True)

class WebastoTargetCurrentSensor(CoordinatorEntity[WebastoSolarCoordinator], SensorEntity):
    _attr_has_entity_name = True
    _attr_name = "Target current"
    _attr_native_unit_of_measurement = "A"
    _attr_icon = "mdi:flash"

    def __init__(self, coordinator: WebastoSolarCoordinator, entry: ConfigEntry):
        super().__init__(coordinator)
        self.entry = entry
        self._attr_unique_id = f"{entry.entry_id}_target_current"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name="Webasto Solar Charge",
            manufacturer="Community",
            model="Webasto Solar Charge",
        )

    @property
    def native_value(self):
        return self.coordinator.data.target_a

    @property
    def extra_state_attributes(self):
        return {
            "solar_mode": self.coordinator.data.solar_mode,
            "net_w": self.coordinator.data.last_net_w,
            "surplus_w": self.coordinator.data.last_surplus_w,
            "charge_point_state": self.coordinator.data.last_cp_state,
        }
