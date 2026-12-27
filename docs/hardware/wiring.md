# Wiring & Connections

!!! danger "Power off before wiring"
    Disconnect USB and motor power before plugging or unplugging cables. Pin numbers below are **connector pin numbers**—confirm pin 1 on your connector datasheet or with a continuity test before powering up.

<div class="guide-desktop" markdown>

[![Top-view board connector locations.](../assets/images/board-tour.svg)](../assets/images/board-tour.svg)

</div>

<div class="guide-mobile" markdown>

![Board connector overview](../assets/images/board-tour-detail-1.svg)

1. **Camera (`J6`):** Meter & shutter contacts.
2. **Drivers (`U1`/`U2`/`U5`/`U6`):** 2 axes per IC.
3. **Controls (`J5`):** Relay, `LOG2`, `SWITCH`, E-stop.
4. **RJ45 (`1–8`):** Differential motor signals *(never Ethernet)*.
5. **DB37:** Single-ended motor signals.
6. **LEDs:** Power, STEP, and control status.

[Open full diagram](../assets/images/board-tour.svg)

</div>

---

## RJ45 motor outputs { #rj45-motor-outputs }

`RJ45_1` through `RJ45_8` map to channels **1–8**. All eight jacks share the same pinout:

<div class="guide-desktop" markdown>

[![RJ45 pinout: pins 1/2 STEP pair, 3/6 DIR pair, 4/7 +5 V, 5/8 GND.](../assets/images/rj45-pinout.svg)](../assets/images/rj45-pinout.svg)

</div>

<div class="guide-mobile" markdown>

![RJ45 port close-up](../assets/images/rj45-pinout-detail-1.svg)

Twisted pairs: **1/2 (`STEP`)** and **3/6 (`DIR`)**. Never connect Ethernet or PoE.

[Open full diagram](../assets/images/rj45-pinout.svg)

</div>

| Pin | Signal | Notes |
|---:|---|---|
| 1 | `STEP+` | Positive step (pair with pin 2) |
| 2 | `STEP−` | Complementary step *(actively driven—not GND)* |
| 3 | `DIR+` | Positive direction (pair with pin 6) |
| 4 | `+5 V` | Accessory supply *(not for motors)* |
| 5 | `GND` | Signal ground |
| 6 | `DIR−` | Complementary direction *(actively driven—not GND)* |
| 7 | `+5 V` | Accessory supply *(not for motors)* |
| 8 | `GND` | Signal ground |

!!! warning "Watch out for Ethernet and V1 cables"
    - **Never plug into Ethernet or PoE.**
    - **Upgrading from V1?** Pins **2 and 6** changed from `GND` in V1 to active `STEP−` / `DIR−` outputs in V2. Reusing a V1 cable that grounds pins 2 or 6 can short the driver chip.
    - Use twisted pairs for **1/2** and **3/6**. For single-ended or optocoupled drivers, follow your driver's manual—do not ground `STEP−` or `DIR−`.
    - Avoid driving two receivers simultaneously on the same channel via RJ45 and DB37 without checking combined load.

---

## DB37 motor outputs

Mirrors channels **1–8** as **single-ended positive signals only** (no `STEP−` / `DIR−` outputs).

<div class="guide-desktop" markdown>

[![DB37 pin mapping for channels 1–8, GND, +5 V, and unconnected pins.](../assets/images/db37-pinout.svg)](../assets/images/db37-pinout.svg)

</div>

<div class="guide-mobile" markdown>

![DB37 connector close-up](../assets/images/db37-pinout-detail-1.svg)

Channels **1–8**: `STEP+` = pins **2–9**, `DIR+` = pins **21–28**. `GND` = **1, 18, 19**. `+5 V` = **20, 37**. Unconnected = **10–17, 29–36**.

[Open full diagram](../assets/images/db37-pinout.svg)

</div>

| Channel | `STEP+` pin | `DIR+` pin |
|---:|---:|---:|
| 1 | 2 | 21 |
| 2 | 3 | 22 |
| 3 | 4 | 23 |
| 4 | 5 | 24 |
| 5 | 6 | 25 |
| 6 | 7 | 26 |
| 7 | 8 | 27 |
| 8 | 9 | 28 |

- **GND:** pins `1, 18, 19`
- **+5 V accessory:** pins `20, 37`
- **Unconnected:** pins `10–17, 29–36` *(no charge pump, limit inputs, or fault return)*

Verify any legacy or Kuper adapter cable pin-by-pin before connecting.

---

## J5: control terminal block

<div class="guide-desktop" markdown>

[![J5 screw terminal numbering top to bottom (7 down to 1).](../assets/images/control-terminal.svg)](../assets/images/control-terminal.svg)

</div>

<div class="guide-mobile" markdown>

![J5 terminal close-up](../assets/images/control-terminal-detail-1.svg)

**Top to bottom on board:** `7` GND · `6` E-stop · `5` SWITCH · `4` RELAY− · `3` RELAY+ · `2` LOG2 · `1` GND.

[Open full diagram](../assets/images/control-terminal.svg)

</div>

| Pin | Function | Connect to |
|---:|---|---|
| 1 | `GND` | Common ground |
| 2 | `LOG2` | 5 V logic-trigger input *(with GND reference)* |
| 3 | `RELAY+` (IN) | Dry-contact side A *(controlled by `LOG1`; no voltage supplied)* |
| 4 | `RELAY−` (OUT) | Dry-contact side B *(controlled by `LOG1`; no voltage supplied)* |
| 5 | `SWITCH` | Normally-open pushbutton to `GND` (pin 1 or 7) |
| 6 | `E-stop` | Stop contact to `GND` (pin 1 or 7) |
| 7 | `GND` | Common ground |

Do not apply external voltage to `SWITCH` or `E-stop`. See [Triggers, Switches & Relay](../setup/triggers.md) and [E-Stop Setup](../setup/estop.md).

---

## J6: camera remote release { #j6-camera-remote-release }

`J6` (`SJ-2523-SMT-TR`, 2.5 mm jack) provides isolated contact closures for a camera remote-release cable:

| PCB pad | Function |
|---:|---|
| 1 | Camera common *(isolated from shield GND)* |
| 2 | Shutter contact (to camera common) |
| 3 | Meter / pre-shutter contact (to camera common) |

<div class="guide-desktop" markdown>

[![Camera jack J6 location and PCB contact pads.](../assets/images/camera-contacts.svg)](../assets/images/camera-contacts.svg)

</div>

<div class="guide-mobile" markdown>

![Camera jack close-up](../assets/images/camera-contacts-detail-1.svg)

**PCB pads:** `1` common · `2` shutter · `3` meter/pre-shutter. Continuity-check your plug before wiring.

[Open full diagram](../assets/images/camera-contacts.svg)

</div>

!!! warning "Verify cable tip/ring/sleeve before plugging in"
    The table above lists **PCB pads**, not plug tip/ring/sleeve assignments. Continuity-check your camera cable against your camera's manual before use.

`J6` triggers shutter/meter only—it does not carry live view or image data. Follow [Dragonframe's camera setup guide](https://www.dragonframe.com/camera-support/) for USB capture.

---

## Arduino GIGA pin mapping { #giga-signals-for-firmware-configuration }

The **first five V2 boards have swapped Arduino header pins** and need the [corrected batch firmware](../setup/firmware.md#first-five-v2-boards-swapped-pinouts). External connector wiring above is identical on all V2 boards.

| Function | Standard V2 | First five V2 boards (swapped) |
|---|---|---|
| `STEP` 1–8 | `D22, D24, D26, D28, D30, D32, D34, D36` | `D23, D25, D27, D29, D31, D33, D35, D37` |
| `DIR` 1–8 | `D23, D25, D27, D29, D31, D33, D35, D37` | `D22, D24, D26, D28, D30, D32, D34, D36` |
| `LOG1` / relay | `D40` | `D41` |
| `LOG2` | `D41` | `D40` |
| E-stop input | `D48` | `D49` |
| `SWITCH` input | `D49` | `D48` |
| Camera meter / shutter | `D52` / `D53` | `D53` / `D52` |

Do not reuse V1 pin-swapped firmware on any V2 board.
