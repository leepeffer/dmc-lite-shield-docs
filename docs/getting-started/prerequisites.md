# Prerequisites

## Required

- **DMC Lite Shield (Rev 2.1)** and **Arduino GIGA R1 WiFi**
- **Computer with Dragonframe** *(2024.01 or newer)* and a **USB-C data cable**
- **External STEP/DIR driver** and motor for each axis
- **Motor power supply** for your drivers
- **Signal cables** that match the [pinouts](../hardware/wiring.md)
- **Stop switch and power cutoff** for your rig ([E-Stop Setup](../setup/estop.md))

## Optional

- **Regulated 12 V DC supply** ([12 V Power Input](../hardware/power.md))
- **Normally-open pushbutton** for `SWITCH`
- **Accessory** with a dry-contact or 5 V logic input
- **Camera remote-release cable** for `J6`

## Choosing motor drivers

Check your driver's input voltage, current, and timing against these outputs:

- **RJ45:** differential 5 V (`STEP+`/`STEP−`, `DIR+`/`DIR−`)
- **DB37:** single-ended 5 V (`STEP+`, `DIR+`)

Choose one type. The board is [not designed to use RJ45 and DB37 at the same time](../hardware/wiring.md#one-connector-type).
