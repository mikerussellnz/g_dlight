# dLight for Home Assistant

A local Home Assistant integration for dLight lamp.

## Supported operations

| Operation | Support | Details |
| --- | --- | --- |
| Discovery | Supported | Discovers devices advertising the `_ged7._tcp.local.` Zeroconf/mDNS service. The discovered device is available for confirmation in the Home Assistant config flow. |
| Manual /WiFi setup | Not supported | Devices must be already connected to the WiFi and will be discovered automatically over Zeroconf/mDNS. |
| On / off | Supported | Turns the light on or off through its Home Assistant light entity. |
| Brightness | Supported | Reads and changes brightness in Home Assistant's `0-255` range. The integration maps brightness to the device's native `1-100` range. |
| Color temperature | Supported | Reads and changes color temperature in Kelvin. The supported range is `2600-6000 K`. |
| Combined control | Supported | Turning on the light can apply a brightness and/or color temperature supplied in the same Home Assistant action. |
| State updates | Supported | Polls the device every 5 seconds for on/off, brightness, and color-temperature state. |
| RGB / full-color control | Not supported | The lamp does not support RGB, only color temperature. |

## Setup

1. Install the integration through HACS or place `custom_components/g_dlight` in your Home Assistant configuration directory.
2. Restart Home Assistant.
3. Open **Settings > Devices & services**.
4. Confirm the discovered **dLight** device.

The device and Home Assistant must be able to reach each other on the local network. The integration communicates with dLight on TCP port `3333`.
