"""Support for NS1 Temperature Sensor."""
from __future__ import annotations

import logging

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfTemperature
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant,
    config_entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up NS1 Temperature sensors from a config entry."""
    coordinator = hass.data[DOMAIN][config_entry.entry_id]["coordinator"]

    entities = []
    for device_id, device_data in coordinator.data.items():
        entities.append(NS1TemperatureSensor(coordinator, device_id, device_data))

    async_add_entities(entities)


class NS1TemperatureSensor(CoordinatorEntity, SensorEntity):
    """Representation of an NS1 Temperature Sensor."""

    _attr_device_class = SensorDeviceClass.TEMPERATURE
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_native_unit_of_measurement = UnitOfTemperature.CELSIUS
    _attr_has_entity_name = True

    def __init__(self, coordinator, device_id: str, device_data: dict) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self._device_id = device_id
        self._attr_unique_id = f"{device_id}_temperature"

        # Get device name from device info
        device_info = device_data.get("device_info", {})
        device_name = device_info.get("name", f"NS1 Sensor {device_id}")

        self._attr_name = "Temperature"
        self._attr_device_info = {
            "identifiers": {(DOMAIN, device_id)},
            "name": device_name,
            "manufacturer": "Mocreo",
            "model": "NS1",
        }

    @property
    def native_value(self) -> float | None:
        """Return the state of the sensor."""
        device_data = self.coordinator.data.get(self._device_id)
        if not device_data:
            return None

        details = device_data.get("details", {})
        properties = details.get("properties", {})
        temp_raw = properties.get("temperature")

        if temp_raw is None:
            return None

        # Convert temperature with 2 implied decimals
        # e.g., 2150 -> 21.50°C
        try:
            return float(temp_raw) / 100
        except (ValueError, TypeError):
            _LOGGER.error("Invalid temperature value: %s", temp_raw)
            return None

    @property
    def available(self) -> bool:
        """Return if entity is available."""
        return (
            self.coordinator.last_update_success
            and self._device_id in self.coordinator.data
        )
