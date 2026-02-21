# Webasto Solar Charge for Home Assistant

A small custom integration that implements simple solar only EV charging control for a Webasto wallbox that is controlled via the Home Assistant Modbus integration.

It computes a target current in amps based on your net power sensor:
positive value means you import from grid
negative value means you export to grid

When Solar Mode is ON, charging current is reduced to a pause value unless there is enough export to support the minimum charging current.
When Solar Mode is OFF, it writes a fixed max current.

This integration writes using the existing Home Assistant `modbus.write_register` service.

## What you get

1. A switch entity `switch.webasto_solar_mode` to enable or disable solar mode
2. A sensor entity `sensor.webasto_target_current` that shows the current target in amps
3. Optional attributes for net power, surplus and charge point state

## Requirements

Home Assistant Modbus integration configured and working.
A net power sensor entity, for example `sensor.huidig_energiegebruik` where negative means export.
Your Modbus hub name, slave id, and register address for the current limit.

## Install

### HACS
Add this repository as a custom repository in HACS with type Integration.
Install and restart Home Assistant.

### Manual
Copy `custom_components/webasto_solar_charge` into your Home Assistant `custom_components` directory and restart.

## Configure

Settings -> Devices and Services -> Add Integration -> Webasto Solar Charge

You will be asked for:
Net power sensor entity id
Charge point state sensor entity id optional
Modbus hub name
Slave id
Register address
Update interval seconds
Buffer watts, min amps, pause amps, max amps

## Notes

This integration does not change phase count.
It only writes an amp limit.

## License
MIT
