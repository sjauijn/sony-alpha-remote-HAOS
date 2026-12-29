from __future__ import annotations

from bleak.exc import BleakError

from homeassistant.components import persistent_notification
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.translation import async_get_translations

from .const import DOMAIN

GATT_ERROR_REMOTE_DISABLED = 0x90

async def async_handle_command_error(
    hass: HomeAssistant, entry_id: str, err: Exception
) -> HomeAssistantError:
    if (
        isinstance(err, BleakError)
        and getattr(err, "code", None) == GATT_ERROR_REMOTE_DISABLED
    ):
        key = "remote_disabled"
    else:
        key = "command_failed"

    translations = await async_get_translations(
        hass, hass.config.language, "exceptions", [DOMAIN]
    )
    message = translations[f"component.{DOMAIN}.exceptions.{key}.message"].format(
        error=err
    )

    persistent_notification.async_create(
        hass,
        message,
        title="Sony Alpha Remote",
        notification_id=f"{DOMAIN}_{entry_id}_{key}",
    )

    return HomeAssistantError(
        translation_domain=DOMAIN,
        translation_key=key,
        translation_placeholders={"error": str(err)},
    )
