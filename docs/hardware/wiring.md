# Wiring & Connections

!!! danger "Power off before wiring"
    Disconnect USB, 12 V, and motor power before you change cables. Find pin 1 on each connector before you apply power.

<div class="guide-desktop" markdown>

[![Top-view board connector locations.](../assets/images/board-tour.svg)](../assets/images/board-tour.svg)

</div>

<div class="guide-mobile" markdown>

![Board connector overview](../assets/images/board-tour-detail-1.svg)

1. Camera (`J6`)
2. Drivers (`U1`–`U4`)
3. Controls (`J5`)
4. RJ45 motor outputs
5. DB37 motor output
6. LEDs

[Open full diagram](../assets/images/board-tour.svg)

</div>

---

## RJ45 motor outputs { #rj45-motor-outputs }

`RJ45_1` to `RJ45_8` are channels **1–8**. All jacks have the same pinout.

<div class="guide-desktop" markdown>

[![RJ45 pinout: pins 1/2 STEP pair, 3/6 DIR pair, 4/7 +5 V, 5/8 GND.](../assets/images/rj45-pinout.svg)](../assets/images/rj45-pinout.svg)

</div>

<div class="guide-mobile" markdown>

![RJ45 port close-up](../assets/images/rj45-pinout-detail-1.svg)

[Open full diagram](../assets/images/rj45-pinout.svg)

</div>

| Pin | Signal | Notes |
|---:|---|---|
| 1 | `STEP+` | Pair with pin 2 |
| 2 | `STEP−` | Active output, **not GND** |
| 3 | `DIR+` | Pair with pin 6 |
| 4 | `+5 V` | Accessory supply *(not for motors)* |
| 5 | `GND` | Signal ground |
| 6 | `DIR−` | Active output, **not GND** |
| 7 | `+5 V` | Accessory supply *(not for motors)* |
| 8 | `GND` | Signal ground |

!!! warning "Watch out for Ethernet and V1 cables"
    - **Never plug into Ethernet or PoE.**
    - **V1 cables:** Pins **2 and 6** were `GND` on V1. A cable that grounds them can short the driver chip.
    - Use twisted pairs for **1/2** and **3/6**. For single-ended or optocoupled drivers, follow the driver's manual. Do not ground `STEP−` or `DIR−`.
    - **Use RJ45 or DB37, never both at the same time.** See [Use one connector type](#one-connector-type).

---

## Use RJ45 or DB37, not both { #one-connector-type }

!!! warning "Do not use the RJ45 ports and the DB37 at the same time"
    The board is not designed for this. The DB37 carries the same 8 channels as the RJ45 ports, from the same driver chips. It does not add more axes. Connect your drivers through the RJ45 ports **or** through the DB37, and leave the other type unplugged.

---

## DB37 motor outputs

The same channels **1–8**, **single-ended** (no `STEP−` / `DIR−`).

<div class="guide-desktop" markdown>

[![DB37 pin mapping for channels 1–8, GND, +5 V, and unconnected pins.](../assets/images/db37-pinout.svg)](../assets/images/db37-pinout.svg)

</div>

<div class="guide-mobile" markdown>

![DB37 connector close-up](../assets/images/db37-pinout-detail-1.svg)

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

Check any legacy or Kuper adapter cable pin by pin.

---

## J5: screw terminal block { #j5-screw-terminal }

!!! danger "Pin 1 is +12 V, not ground"
    Pin 1 is a power input for regulated 12 V DC.

<div class="guide-desktop" markdown>

[![J5 screw terminals, top to bottom: 9 GND, 8 E-stop, 7 SWITCH, 6 relay out, 5 relay in, 4 logic output, 3 GND, 2 GND, 1 +12 V.](../assets/images/control-terminal.svg)](../assets/images/control-terminal.svg)

</div>

<div class="guide-mobile" markdown>

![J5 terminal close-up](../assets/images/control-terminal-detail-1.svg)

[Open full diagram](../assets/images/control-terminal.svg)

</div>

| Pin | Function | Connect to |
|---:|---|---|
| 1 | `+12V` | 12 V DC supply positive *([optional](power.md))* |
| 2 | `GND` | 12 V supply negative |
| 3 | `GND` | Ground for the logic output |
| 4 | Logic output *(printed `LOG2` or `LOGIC 0`)* | 5 V logic-trigger input |
| 5 | `RLY IN` | Relay dry contact, side A *(supplies no voltage)* |
| 6 | `RLY OUT` | Relay dry contact, side B *(supplies no voltage)* |
| 7 | `SWITCH` | Normally open pushbutton to `GND` (pin 9) |
| 8 | `E-STOP` | Stop contact to `GND` (pin 9) |
| 9 | `GND` | Ground for `SWITCH` and E-stop |

All `GND` pins connect together. Do not apply voltage to `SWITCH` or `E-STOP`. See [Triggers](../setup/triggers.md) and [E-Stop Setup](../setup/estop.md).

---

## J6: camera remote release { #j6-camera-remote-release }

A 2.5 mm jack with isolated contacts. The shield closes tip or ring to the sleeve.

| Plug contact | PCB pad | Function |
|---|---:|---|
| Tip | 2 | Shutter |
| Ring | 3 | Meter / focus |
| Sleeve | 1 | Camera common *(isolated from shield GND)* |

<div class="guide-desktop" markdown>

[![Camera jack J6: tip is shutter, ring is meter/focus, sleeve is common.](../assets/images/camera-contacts.svg)](../assets/images/camera-contacts.svg)

</div>

<div class="guide-mobile" markdown>

![Camera jack close-up](../assets/images/camera-contacts-detail-1.svg)

[Open full diagram](../assets/images/camera-contacts.svg)

</div>

!!! warning "Check your camera cable"
    Pin orders vary. Compare your cable with your camera manual first.

`J6` does not carry live view or images. For USB capture, see [Dragonframe's camera guide](https://www.dragonframe.com/camera-support/).

---

## Arduino GIGA pin mapping { #giga-signals-for-firmware-configuration }

These match the unchanged Dragonframe `dmc-lite` sketch. Do not use V1 pin-swapped firmware.

| Function | GIGA pins | Name in the sketch |
|---|---|---|
| `STEP` 1–8 | `D22, D24, D26, D28, D30, D32, D34, D36` | `PIN_STEP1`–`8` |
| `DIR` 1–8 | `D23, D25, D27, D29, D31, D33, D35, D37` | `PIN_DIR1`–`8` |
| Logic output | `D40` | `LOGIC_OUT_0` |
| Relay | `D41` | `LOGIC_OUT_1` |
| E-stop input | `D48` | `KILL_SWITCH_PIN` *(off by default)* |
| `SWITCH` input | `D49` | `LOGIC_SWITCH_PIN` *(off by default)* |
| Camera meter / shutter | `D52` / `D53` | `PIN_CAM_METER` / `PIN_CAM_SHUTTER` |
