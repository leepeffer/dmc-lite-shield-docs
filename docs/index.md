---
hide:
  - navigation
  - toc
---

# DMC Lite Shield Manual

The **DMC Lite Shield (Rev 2.1)** turns an **Arduino GIGA R1 WiFi** into an 8-axis **Dragonframe** motion controller.

!!! tip "Quick links"
    - **Upgrading from V1?** [Check your RJ45 cables first](changelog.md#upgrading-from-v1)
    - **Testing a new board?** [Open the test checklist](testing.md)
    - **Board marked Rev 2?** [First five boards (Rev 2)](rev-2.md)

## Quick start: first motor movement

1. **[Connect the hardware](getting-started/overview.md)** — Mount the shield and wire one axis.
2. **[Flash the Arduino](setup/firmware.md)** — Upload `dmc_m7` and `dmc_m4`.
3. **[Connect Dragonframe](setup/dragonframe.md)** — Test the E-stop, then jog one axis slowly.

!!! warning "Four rules before you power up"
    - **RJ45 ports are not Ethernet.** Never connect a network switch or PoE.
    - **The shield does not power motors.** Use external drivers with their own supply.
    - **`J5` pin 1 is a 12 V input.** Never connect 24 V.
    - **Power off first.** Disconnect USB, 12 V, and motor power before you change cables or chips.

## Board tour

<div class="guide-desktop" markdown>

[![Rev 2.1 top-view board tour: camera, replaceable drivers, controls, eight RJ45 ports, DB37 and indicators.](assets/images/board-tour.svg)](assets/images/board-tour.svg)

</div>

<div class="guide-mobile" markdown>

![Board tour overview](assets/images/board-tour-detail-1.svg)

1. **Camera (J6):** Meter and shutter
2. **Drivers (U1–U4):** Two axes each
3. **Controls (J5):** 12 V, logic, relay, SWITCH, E-stop
4. **RJ45 (1–8):** Motor outputs *(never Ethernet)*
5. **DB37:** Same 8 axes, single-ended *(use instead of RJ45, not with it)*
6. **LEDs:** Power, STEP, and control status

[Open full diagram](assets/images/board-tour.svg)

</div>

## Key connectors and components

<div class="grid" style="grid-template-columns: repeat(auto-fit, minmax(min(100%, 24rem), 1fr));" markdown>

[![Eight RJ45 motor ports highlighted.](assets/images/focus-rj45.svg)](assets/images/focus-rj45.svg)

<div class="guide-mobile" markdown>

**RJ45 motor ports** — CH1–4 top, CH5–8 bottom

</div>

[![DB37 motor output highlighted.](assets/images/focus-db37.svg)](assets/images/focus-db37.svg)

<div class="guide-mobile" markdown>

**DB37 motor output**

</div>

[![Four replaceable driver ICs highlighted.](assets/images/focus-drivers.svg)](assets/images/focus-drivers.svg)

<div class="guide-mobile" markdown>

**Replaceable drivers** — U1–U4

</div>

[![J5 screw terminal block highlighted.](assets/images/focus-terminal.svg)](assets/images/focus-terminal.svg)

<div class="guide-mobile" markdown>

**J5 screw terminal**

</div>

</div>

## Find what you need

| Topic | Go to |
|---|---|
| Pinouts & cables | [Wiring & Connections](hardware/wiring.md) |
| 12 V power | [12 V Power Input](hardware/power.md) |
| Firmware | [Flash Arduino](setup/firmware.md) |
| Board LEDs | [LED Indicators](hardware/indicators.md) |
| Buttons, relay & logic triggers | [Triggers, Switches & Relay](setup/triggers.md) |
| Stop switch | [E-Stop Setup](setup/estop.md) |
| Damaged driver chip | [Replacing a Driver](hardware/driver-replacement.md) |
| Limits and specs | [Specifications](hardware/specifications.md) |
| Problems | [Troubleshooting](troubleshooting.md) · [FAQ](faq.md) |

*For Rev 2.1 boards, marked `DMC Lite · Rev 2.1`. V1 has different pinouts. [Illustration sources](image-plan.md)*
