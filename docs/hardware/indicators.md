# LED Indicators

<div class="guide-desktop" markdown>

[![Board LED map showing Power, E-stop, SWITCH, Relay, logic output, and CH1–8 STEP indicators.](../assets/images/led-map.svg)](../assets/images/led-map.svg)

</div>

<div class="guide-mobile" markdown>

![Power, E-stop, and SWITCH LEDs](../assets/images/led-map-detail-1.svg)

**P** Power · **E** E-stop · **S** `SWITCH`

![Relay and logic output LEDs](../assets/images/led-map-detail-2.svg)

**R** Relay · **L** Logic output

![STEP LEDs CH1–4](../assets/images/led-map-detail-3.svg)

![STEP LEDs CH5–8](../assets/images/led-map-detail-4.svg)

[Open full diagram](../assets/images/led-map.svg)

</div>

| LED | Ref | Color | Meaning when lit |
|---|---|---|---|
| Power | `D11` | Green | Shield has power |
| CH 1 STEP | `D3` | Blue | Step pulses on channel 1 |
| CH 2–8 STEP | `D18`–`D24` | Blue | Step pulses on channels 2–8 (in order) |
| Relay | `D26` | Green | Relay coil is on (`LOGIC_OUT_1`) |
| Logic output | `D27` | Green | Logic output is on (`LOGIC_OUT_0`) |
| `SWITCH` | `D28` | Green | `SWITCH` terminal is grounded |
| E-stop | `D1` | Red | E-stop terminal is grounded |

- **STEP LEDs show signals, not motor movement.** They flash at low speed and look solid at high speed. A motor can be energized while its LED is off.
- **A normally-closed E-stop reverses `D1`.** It is **on** normally and **off** when stopped. See [E-Stop Setup](../setup/estop.md).
- **LEDs do not check external wiring or firmware settings.** See [Troubleshooting](../troubleshooting.md).
