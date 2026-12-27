# Triggers, Switches & Relay

!!! warning "First five V2 boards — swapped pinouts"
    Use the [corrected batch firmware](firmware.md#first-five-v2-boards-swapped-pinouts): LOG1/relay is **`D41`**, LOG2 is **`D40`**, and `SWITCH` is **`D48`**. External `J5` wiring is unchanged.

Use the `J5` terminal block to let Dragonframe trigger external gear (relay or 5 V logic) or let a physical pushbutton trigger actions in Dragonframe.

## Which connection should I use?

| You want to… | Use on `J5` | Notes |
|---|---|---|
| Trigger a dry-contact / switch input | **Pins 3 & 4** (`RELAY+` / `RELAY−`) | Floating contact driven by `LOG1` (`D40`); supplies no voltage |
| Trigger a 5 V logic-level input | **Pin 2** (`LOG2`) + **GND** (pin 1 or 7) | Buffered 5 V signal from `D41` with 1 kΩ series resistor |
| Connect a pushbutton to trigger Dragonframe | **Pin 5** (`SWITCH`) + **GND** (pin 1 or 7) | Normally-open button to GND; pulls `D49` low |
| Trigger a camera remote release | **`J6` jack** | Isolated contacts; see [Camera Wiring](../hardware/wiring.md#j6-camera-remote-release) |

<div class="guide-desktop" markdown>

[![J5 screw terminals top to bottom: 7 GND, 6 E-stop, 5 SWITCH, 4 RELAY-, 3 RELAY+, 2 LOG2, 1 GND.](../assets/images/control-terminal.svg)](../assets/images/control-terminal.svg)

</div>

<div class="guide-mobile" markdown>

![J5 terminal block close-up](../assets/images/control-terminal-detail-1.svg)

**Top to bottom on the board:**

| Pin | Connection |
|---|---|
| 7 | GND |
| 6 | E-stop (to GND) |
| 5 | SWITCH (NO button to GND) |
| 4 | RELAY− (floating contact B) |
| 3 | RELAY+ (floating contact A) |
| 2 | LOGIC (`LOG2` output) |
| 1 | GND |

[Open full diagram](../assets/images/control-terminal.svg)

</div>

## Wiring examples

<div class="guide-desktop" markdown>

[![Three wiring examples: pushbutton to SWITCH+GND, dry-contact relay across pins 3 and 4, LOG2+GND to a logic receiver.](../assets/images/trigger-wiring.svg)](../assets/images/trigger-wiring.svg)

</div>

<div class="guide-mobile" markdown>

- **Pushbutton (`SWITCH`):** Normally-open button between `J5` **5** and **GND** (1 or 7).
- **Relay:** Connect `J5` **3 & 4** across your device's dry-contact input. No voltage supplied.
- **Logic (`LOG2`):** `J5` **2** = signal, **1 or 7** = GND. Signal only—do not drive lamps or coils directly.

[Open full diagram](../assets/images/trigger-wiring.svg)

</div>

## Configure in Dragonframe

Connect your board first ([First Motor Movement](dragonframe.md)), then open **Scene → Triggers**.

!!! tip "Mapping `LOG1` (relay) and `LOG2` in Dragonframe"
    On this shield, **`LOG1` drives the relay (`D26`)** and **`LOG2` drives pin 2 (`D27`)**. Because Dragonframe's Triggers UI labels vary by controller, toggle each logic output once while watching `D26` and `D27` to confirm which UI control drives which output.

---

## 1. Pushbutton to shoot a frame

1. **Wire (power off):** Connect a normally-open, voltage-free button between **`J5` pin 5** and **GND** (pin 1 or 7). Never apply external voltage.
2. **Firmware:** Ensure `LOGIC_SWITCH_PIN D49` is enabled (already enabled in our [preconfigured V2 ZIPs](firmware.md#ready-to-upload-v2-sketches)).
3. **Dragonframe:** In **Scene → Triggers**, set the switch input action to **Shoot** (or playback).
4. **Test:** Press once and confirm `D28` lights and Dragonframe takes a single frame.

## 2. Relay output (dry contact)

Use for devices that accept a simple contact closure.

!!! danger "Low-voltage control inputs only"
    The relay pins supply **no voltage**. Do not wire mains AC power or directly switch high-current lamps on this open board.

1. **Test unattached first:** Trigger `LOG1` in **Scene → Triggers** and check continuity across `J5` **pins 3 & 4** with a multimeter (`D26` shows coil drive).
2. **Wire (power off):** Connect your device's two contact-input terminals to **`J5` pins 3 and 4**.
3. **Tune timing:** Set your event and hold duration in Dragonframe. Mechanical relays have switching delay—they aren't meant for rapid step pulses.

## 3. Logic output (`LOG2` / work light)

Use for devices that expect a 5 V logic-level trigger (such as an external work-light controller).

1. **Wire (power off):** Connect **`J5` pin 2 (`LOG2`)** to the receiver's trigger input and **GND (pin 1 or 7)** to its signal common.
2. **Check receiver load:** `LOG2` has a **1 kΩ series resistor**, so it is for high-impedance logic inputs only—not lamps, relays, or motors.
3. **Configure & test:** Select the output that lights `D27` in **Scene → Triggers**, choose your event (or work-light mode), and verify the connected device turns on and off cleanly before shooting.
