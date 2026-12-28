---
title: First five boards (Rev 2)
description: Firmware, pin mapping, and wiring differences for the first five DMC Lite boards, marked Rev 2.
---

# First five boards (Rev 2)

Only for boards marked **`DMC Lite · Rev 2`**, with a **7-pin** `J5` terminal. For Rev 2.1, use the [main manual](index.md).

!!! danger "Use this page for firmware and `J5` wiring"
    Do not use Rev 2.1 firmware, unchanged Dragonframe sketches, or Rev 2.1 `J5` pin numbers on a Rev 2 board.

[![Rev 2 board, isometric view.](assets/images/rev-2-board-isometric.png)](assets/images/rev-2-board-isometric.png)

## Firmware

| Download | Stops when |
|---|---|
| [Normally-open E-stop (ZIP)](downloads/dmc-lite-v2-first-five-swapped-pinouts-2026-11-09-normally-open.zip) | Contact closes |
| [Normally-closed E-stop (ZIP)](downloads/dmc-lite-v2-first-five-swapped-pinouts-2026-11-28-normally-closed.zip) | Contact opens, or a wire breaks |

1. [Upload](setup/firmware.md#upload-both-cores-in-arduino-ide) **both** `dmc_m7` and `dmc_m4`. M7 alone does not correct the motor pins.
2. Disconnect all power, including USB, then reconnect.
3. Test the E-stop, then jog one unloaded motor slowly in both directions.

## J5 terminal

<div class="guide-desktop" markdown>

[![Rev 2 J5 terminal, top to bottom: 7 GND, 6 E-stop, 5 SWITCH, 4 RELAY−, 3 RELAY+, 2 LOGIC, 1 GND.](assets/images/rev-2-control-terminal.svg)](assets/images/rev-2-control-terminal.svg)

</div>

<div class="guide-mobile" markdown>

![Rev 2 J5 terminal close-up](assets/images/rev-2-control-terminal-detail-1.svg)

</div>

| Pin | Printed label | Connect to |
|---:|---|---|
| 1 | `GND` | Common ground |
| 2 | `LOGIC` | 5 V logic-trigger input |
| 3 | `RELAY+` | Dry-contact side A |
| 4 | `RELAY-` | Dry-contact side B |
| 5 | `SWITCH` | Normally open button to GND |
| 6 | `E-STOP` | Stop contact to GND |
| 7 | `GND` | Common ground |

Rev 2 has **no 12 V input**.

## Arduino GIGA pins

| Function | Rev 2 pins |
|---|---|
| `STEP` 1–8 | `D23, D25, D27, D29, D31, D33, D35, D37` |
| `DIR` 1–8 | `D22, D24, D26, D28, D30, D32, D34, D36` |
| Relay (`LOGIC_OUT_0`) | `D41` |
| Logic output (`LOGIC_OUT_1`) | `D40` |
| E-stop input | `D49` |
| `SWITCH` input | `D48` |
| Camera meter / shutter | `D53` / `D52` |

The first Dragonframe logic output drives the **relay**. The second drives the **logic terminal**.

## Driver sockets

| Socket | Channels |
|---|---|
| `U1` | 1 & 2 |
| `U2` | 3 & 4 |
| `U5` | 5 & 6 |
| `U6` | 7 & 8 |

<div class="guide-desktop" markdown>

[![Rev 2 driver sockets U1, U2, U5 and U6, with pin 1 at the upper left.](assets/images/rev-2-driver-map.svg)](assets/images/rev-2-driver-map.svg)

</div>

<div class="guide-mobile" markdown>

![Rev 2 sockets U1 and U2](assets/images/rev-2-driver-map-detail-1.svg)

![Rev 2 sockets U5 and U6](assets/images/rev-2-driver-map-detail-2.svg)

</div>

Use the same chips and [replacement steps](hardware/driver-replacement.md#replacement-steps) as Rev 2.1.

## Same as Rev 2.1

- [RJ45](hardware/wiring.md#rj45-motor-outputs), [DB37](hardware/wiring.md#db37-motor-outputs), and [camera](hardware/wiring.md#j6-camera-remote-release) pinouts
- [First motor movement](setup/dragonframe.md) and the [board test checklist](testing.md) *(skip the 12 V test)*
- [LED meanings](hardware/indicators.md)
