"""Sensor platform for Claude Usage integration."""
from __future__ import annotations

from homeassistant.components.sensor import (
    SensorEntity,
    SensorStateClass,
)
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import (
    CoordinatorEntity,
    DataUpdateCoordinator,
)

from .const import DOMAIN


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the sensor platform."""
    coordinator = hass.data[DOMAIN][entry.entry_id]

    sensors = [
        ClaudeUsageSensor(coordinator, "five_hour", "Current Session (5-hour)", "mdi:timer-sand", unit="%"),
        ClaudeUsageSensor(coordinator, "seven_day", "All Models (Weekly)", "mdi:calendar-week", unit="%"),
        ClaudeUsageSensor(coordinator, "sonnet", "Sonnet Only (Weekly)", "mdi:star", unit="%"),
        ClaudeStatusSensor(coordinator, "status", "Usage Status", "mdi:information"),
    ]

    async_add_entities(sensors)


class ClaudeUsageSensor(CoordinatorEntity, SensorEntity):
    """Representation of a Claude Usage sensor."""

    def __init__(
        self,
        coordinator: DataUpdateCoordinator,
        sensor_type: str,
        name: str,
        icon: str,
        unit: str | None = None,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self._sensor_type = sensor_type
        self._attr_name = f"Claude {name}"
        self._attr_unique_id = f"claude_usage_{sensor_type}"
        self._attr_icon = icon
        self._attr_native_unit_of_measurement = unit
        self._attr_state_class = SensorStateClass.MEASUREMENT

    @property
    def native_value(self) -> int | float | None:
        """Return the state of the sensor."""
        if not self.coordinator.data:
            return None

        data = self.coordinator.data

        if self._sensor_type == "five_hour":
            return round(data.get("five_hour", {}).get("utilization", 0), 1)

        elif self._sensor_type == "seven_day":
            return round(data.get("seven_day", {}).get("utilization", 0), 1)

        elif self._sensor_type == "sonnet":
            sonnet_data = data.get("seven_day_sonnet")
            if sonnet_data is None:
                return None
            return round(sonnet_data.get("utilization", 0), 1)

        return None

    @property
    def extra_state_attributes(self) -> dict[str, any]:
        """Return additional state attributes."""
        if not self.coordinator.data:
            return {}

        attrs = {"last_updated": self.coordinator.last_update_success}

        data = self.coordinator.data

        if self._sensor_type == "five_hour":
            attrs["resets_at"] = data.get("five_hour", {}).get("resets_at")
        elif self._sensor_type == "seven_day":
            attrs["resets_at"] = data.get("seven_day", {}).get("resets_at")
        elif self._sensor_type == "sonnet":
            sonnet_data = data.get("seven_day_sonnet")
            if sonnet_data:
                attrs["resets_at"] = sonnet_data.get("resets_at")

        return attrs


class ClaudeStatusSensor(CoordinatorEntity, SensorEntity):
    """Representation of a Claude Status sensor."""

    def __init__(
        self,
        coordinator: DataUpdateCoordinator,
        sensor_type: str,
        name: str,
        icon: str,
    ) -> None:
        """Initialize the sensor."""
        super().__init__(coordinator)
        self._sensor_type = sensor_type
        self._attr_name = f"Claude {name}"
        self._attr_unique_id = f"claude_usage_{sensor_type}"
        self._attr_icon = icon

    @property
    def native_value(self) -> str | None:
        """Return the state of the sensor."""
        if not self.coordinator.data:
            return None

        data = self.coordinator.data
        seven_day_pct = data.get("seven_day", {}).get("utilization", 0)

        if seven_day_pct < 80:
            return "ok"
        elif seven_day_pct < 95:
            return "warning"
        else:
            return "critical"

    @property
    def extra_state_attributes(self) -> dict[str, any]:
        """Return additional state attributes."""
        if not self.coordinator.data:
            return {}

        data = self.coordinator.data

        sonnet_data = data.get("seven_day_sonnet")
        sonnet_util = sonnet_data.get("utilization", 0) if sonnet_data else 0

        return {
            "five_hour": f"{data.get('five_hour', {}).get('utilization', 0):.1f}%",
            "weekly": f"{data.get('seven_day', {}).get('utilization', 0):.1f}%",
            "sonnet": f"{sonnet_util:.1f}%",
        }
