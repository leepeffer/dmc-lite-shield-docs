---
hide:
  - navigation
  - toc
---

# DMC Lite Shield Manual

The **DMC Lite Shield (Rev 3)** plugs onto an **Arduino GIGA R1 WiFi** to turn it into an 8-axis **Dragonframe** motion-control controller—with differential motor outputs, replaceable driver chips, per-axis activity LEDs, trigger/E-stop controls, and an optional 12 V input.

!!! tip "Quick links"
    - **Upgrading from V1?** [See what changed](changelog.md) *(check your RJ45 cables first!)*
    - **Testing a new board?** [Open the interactive test checklist](testing.md)
    - **Board marked Rev 2?** [First five boards (Rev 2)](rev-2.md)

## Quick start: first motor movement

1. **[Connect the hardware](getting-started/overview.md)** — Mount the shield on the GIGA and wire one axis with all power off.
2. **[Flash the Arduino](setup/firmware.md)** — Upload the paired `dmc_m7` and `dmc_m4` sketches *(or download our preconfigured ZIPs)*.
3. **[Connect Dragonframe](setup/dragonframe.md)** — Add a `dmc-lite` connection, verify E-stop, and jog one axis slowly.

!!! warning "Four rules before you power up"
    - **RJ45 ports are not Ethernet.** Never plug them into a network switch or PoE port.
    - **The shield sends signals only.** External motor drivers and their own power supply power your motors.
    - **`J5` pin 1 is a 12 V input.** Connect only regulated 12 V DC. Never connect 24 V.
    - **Power off first.** Disconnect USB, 12 V, and motor power before changing cables or removing driver chips.

## Board tour

<div class="guide-desktop" markdown>

[![Rev 3 top-view board tour: camera, replaceable drivers, controls, eight RJ45 ports, DB37 and indicators.](assets/images/board-tour.svg)](assets/images/board-tour.svg)

</div>

<div class="guide-mobile" markdown>

![Board tour overview](assets/images/board-tour-detail-1.svg)

1. **Camera (J6):** Meter and shutter contact closures.
2. **Drivers (U1–U4):** Socketed line-driver ICs, two axes each.
3. **Controls (J5):** 12 V input, logic output, relay, SWITCH, and E-stop terminals.
4. **RJ45 (1–8):** Differential STEP/DIR motor outputs *(never Ethernet)*.
5. **DB37:** Same 8 axes as single-ended outputs.
6. **LEDs:** Power, per-axis STEP activity, and control status.

[Open full diagram](assets/images/board-tour.svg)

</div>

## Key connectors and components

Click any view to enlarge.

<div class="grid" style="grid-template-columns: repeat(auto-fit, minmax(min(100%, 24rem), 1fr));" markdown>

[![Eight RJ45 motor ports highlighted.](assets/images/focus-rj45.svg)](assets/images/focus-rj45.svg)

<div class="guide-mobile" markdown>

**8× RJ45 motor ports** — CH1–4 top, CH5–8 bottom. Differential STEP/DIR to external drivers.

</div>

[![DB37 motor output highlighted.](assets/images/focus-db37.svg)](assets/images/focus-db37.svg)

<div class="guide-mobile" markdown>

**DB37 output** — Same 8 axes, single-ended positive signals.

</div>

[![Four replaceable driver ICs highlighted.](assets/images/focus-drivers.svg)](assets/images/focus-drivers.svg)

<div class="guide-mobile" markdown>

**4× socketed driver ICs** — U1–U4 (`AM26C31IN` / `AM26C31INE4`, 16-pin PDIP).

</div>

[![J5 screw terminal block highlighted.](assets/images/focus-terminal.svg)](assets/images/focus-terminal.svg)

<div class="guide-mobile" markdown>

**J5 screw terminal** — 12 V input, GND, logic output, dry-contact relay, SWITCH, and E-stop.

</div>

</div>

## Find what you need

| Topic | Go to |
|---|---|
| Connector pinouts & cable wiring | [Wiring & Connections](hardware/wiring.md) |
| Powering the board from 12 V | [12 V Power Input](hardware/power.md) |
| Flashing M7/M4 sketches | [Flash Arduino](setup/firmware.md) |
| What every board LED means | [LED Indicators](hardware/indicators.md) |
| Pushbuttons, relay, and logic triggers | [Triggers, Switches & Relay](setup/triggers.md) |
| Wiring and testing a stop switch | [E-Stop Setup](setup/estop.md) |
| Swapping a damaged driver chip | [Replacing a Driver](hardware/driver-replacement.md) |
| Hardware limits and specs | [Specifications](hardware/specifications.md) |
| Fixing common issues | [Troubleshooting](troubleshooting.md) · [FAQ](faq.md) |

*This manual covers the board marked `DMC Lite · Rev 3`. V1 uses different pinouts. Diagrams are drawings of the Rev 3 design—see [Illustration Sources](image-plan.md).*
