# LED Indicators

Board LEDs show local electrical activity—useful for checking signals quickly while setting up or troubleshooting.

<div class="guide-desktop" markdown>

[![Board LED map showing Power, E-stop, SWITCH, Relay, logic output, and CH1–8 STEP indicators.](../assets/images/led-map.svg)](../assets/images/led-map.svg)

</div>

<div class="guide-mobile" markdown>

![Power, E-stop, and SWITCH LEDs](../assets/images/led-map-detail-1.svg)

- **P — Power (`D11`):** Shield powered.
- **E — E-stop (`D1`):** E-stop terminal grounded.
- **S — SWITCH (`D28`):** Button pressed / input low.

![Relay and logic output LEDs](../assets/images/led-map-detail-2.svg)

- **R — Relay (`D26`):** Relay coil is on.
- **L — Logic (`D27`):** Logic output is on.

![STEP LEDs CH1–4](../assets/images/led-map-detail-3.svg)

![STEP LEDs CH5–8](../assets/images/led-map-detail-4.svg)

- **1–8 — STEP activity:** `D3`, `D18`–`D24`.

[Open full diagram](../assets/images/led-map.svg)

</div>

## Reference table

| LED | Ref | Color | Meaning when lit |
|---|---|---|---|
| Power | `D11` | Green | Shield power rail is energized |
| CH 1 STEP | `D3` | Blue | `STEP+` pulses active on channel 1 |
| CH 2–8 STEP | `D18`–`D24` | Blue | `STEP+` pulses active on channels 2–8 (in order) |
| Relay | `D26` | Green | Relay coil is energized (`LOGIC_OUT_1`) |
| Logic output | `D27` | Green | Logic output is on (`LOGIC_OUT_0`) |
| `SWITCH` | `D28` | Green | `SWITCH` terminal is pulled to GND |
| E-stop | `D1` | Red | E-stop terminal is grounded |

## Keep in mind

- **STEP LEDs show signals, not motor position.** Each blue LED follows its `STEP+` signal through its own buffer. It flashes at low speed and looks solid at high speed. An idle motor with the LED off can still be energized by its external driver.
- **Normally-closed E-stop flips `D1`.** Because a healthy NC switch grounds `J5` pin 8, the red LED stays **on** during normal operation and turns **off** when stopped. See [E-Stop Setup](../setup/estop.md).
- **LEDs don't verify downstream wiring.** For example, `D26` shows relay coil drive (not external wiring), and `D28` shows the button closed (not that firmware has `SWITCH` enabled).

If an LED looks wrong, check [Troubleshooting](../troubleshooting.md) before swapping parts.
