# Prerequisites

## Required

- **DMC Lite Shield (V2 socketed DIP)** and **Arduino GIGA R1 WiFi**
- **Computer with Dragonframe** *(2024.01 or newer; checked with Dragonframe 2026)* and a **USB-C data cable**
- **External STEP/DIR motor driver** and motor for each axis
- **Motor power supply** sized for your drivers and motors
- **Signal cables** verified against the [V2 pinouts](../hardware/wiring.md)
- **Stop switch / power cutoff** suited to your rig ([E-Stop Setup](../setup/estop.md))

## Optional

- **Pushbutton** (normally open) for the `SWITCH` input
- **Triggerable accessory** (relay dry-contact or 5 V logic input)
- **Camera remote-release cable** for `J6`

## Choosing external motor drivers

Match your drivers to the shield's signal outputs—don't rely on a generic "5 V compatible" label alone:

- **RJ45 ports** output differential 5 V signals (`STEP+`/`STEP−`, `DIR+`/`DIR−`).
- **DB37 port** outputs single-ended 5 V signals (`STEP+`, `DIR+`).
- Neither port supplies motor power. Check your driver's input voltage, current, and timing specs before wiring.
