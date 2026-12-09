"""Config flow for the dLight integration."""

import logging

from homeassistant.config_entries import ConfigFlow, ConfigFlowResult
from homeassistant.helpers.service_info.zeroconf import ZeroconfServiceInfo

from .const import CONF_DEVICE_CODE, CONF_SERVICE_NAME, DOMAIN

_LOGGER = logging.getLogger(__name__)


class ConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for dLight."""

    VERSION = 1

    _discovered_host: str | None = None
    _discovered_service_name: str | None = None
    _discovered_device_id: str | None = None

    async def async_step_user(self, user_input: dict | None = None) -> ConfigFlowResult:
        """Only add devices through automatic discovery."""
        del user_input
        return self.async_abort(reason="discovery_only")

    async def async_step_zeroconf(
        self, discovery_info: ZeroconfServiceInfo
    ) -> ConfigFlowResult:
        """Handle mDNS discovery."""
        _LOGGER.debug(
            "Discovered dLight service: name=%s, host=%s, port=%s, properties=%s",
            discovery_info.name,
            discovery_info.host,
            discovery_info.port,
            discovery_info.properties,
        )
        service_name_parts = discovery_info.name.split("_")
        if len(service_name_parts) < 2 or not service_name_parts[1]:
            return self.async_abort(reason="invalid_service_info")

        device_id = service_name_parts[1].split(".", 1)[0]
        await self.async_set_unique_id(device_id)
        self._abort_if_unique_id_configured()
        self._discovered_device_id = device_id
        self._discovered_service_name = discovery_info.name
        self.context["title_placeholders"] = {"device_id": device_id}
        return await self.async_step_discovery_confirm()

    async def async_step_discovery_confirm(
        self, user_input: dict | None = None
    ) -> ConfigFlowResult:
        """Confirm the discovered device."""
        if user_input is not None:
            return self.async_create_entry(
                title="dLight",
                data={
                    CONF_DEVICE_CODE: self._discovered_device_id,
                    CONF_SERVICE_NAME: self._discovered_service_name,
                },
            )

        self._set_confirm_only()
        return self.async_show_form(
            step_id="discovery_confirm",
            description_placeholders={
                "device_id": self._discovered_device_id or "unknown",
            },
        )
