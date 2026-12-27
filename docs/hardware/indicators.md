# LED Indicators

Board LEDs show local electrical activity—useful for checking signals quickly while setting up or troubleshooting.

<div class="guide-desktop" markdown>

[![Board LED map showing Power, E-stop, SWITCH, Relay, LOG2, and CH1–8 STEP indicators.](../assets/images/led-map.svg)](../assets/images/led-map.svg)

</div>

<div class="guide-mobile" markdown>

![Power, E-stop, and SWITCH LEDs](../assets/images/led-map-detail-1.svg)

- **P — Power (`D11`):** Shield powered.
- **E — E-stop (`D1`):** E-stop terminal grounded.
- **S — SWITCH (`D28`):** Button pressed / input low.

![Relay and LOG2 LEDs](../assets/images/led-map-detail-2.svg)

- **R — Relay (`D26`):** Relay coil driven (`LOG1`).
- **L — LOG2 (`D27`):** `LOG2` output active.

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
| Relay (`LOG1`) | `D26` | — | Relay coil is energized |
| `LOG2` | `D27` | — | `LOG2` output buffer is active |
| `SWITCH` | `D28` | — | `SWITCH` terminal is pulled to GND |
| E-stop | `D1` | Red | E-stop terminal is grounded |

## Keep in mind

- **STEP LEDs show signals, not motor position.** Each blue STEP LED has a brief hold circuit so fast pulses are visible; at high speed it may look solid. An idle motor with the LED off can still be energized by its external driver.
- **Normally-closed E-stop flips `D1`.** Because a healthy NC switch grounds pin 6, the red LED stays **on** during normal operation and turns **off** when stopped. See [E-Stop Setup](../setup/estop.md).
- **LEDs don't verify downstream wiring.** For example, `D26` shows relay coil drive (not external wiring), and `D28` shows the button closed (not that firmware has `SWITCH` enabled).

If an LED looks wrong, check [Troubleshooting](../troubleshooting.md) before swapping parts.
