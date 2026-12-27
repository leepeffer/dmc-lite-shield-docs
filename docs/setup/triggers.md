# Triggers, Switches & Relay

Use the `J5` terminal block to let Dragonframe trigger external gear (relay or 5 V logic) or let a physical pushbutton trigger actions in Dragonframe.

## Which connection should I use?

| You want to… | Use on `J5` | Notes |
|---|---|---|
| Trigger a dry-contact / switch input | **Pins 5 & 6** (`RLY IN` / `RLY OUT`) | Floating contact, `LOGIC_OUT_1` (`D41`); supplies no voltage |
| Trigger a 5 V logic-level input | **Pin 4** (logic output) + **pin 3** (`GND`) | Buffered 5 V signal, `LOGIC_OUT_0` (`D40`), 1 kΩ series resistor |
| Connect a pushbutton to trigger Dragonframe | **Pin 7** (`SWITCH`) + **pin 9** (`GND`) | Normally open button; pulls `D49` low |
| Trigger a camera remote release | **`J6` jack** | Isolated contacts; see [Camera Wiring](../hardware/wiring.md#j6-camera-remote-release) |

!!! danger "Pin 1 is +12 V, not ground"
    `J5` pin 1 is a [power input](../hardware/power.md). Do not connect a button, relay, or trigger to it.

<div class="guide-desktop" markdown>

[![J5 screw terminals, top to bottom: 9 GND, 8 E-stop, 7 SWITCH, 6 relay out, 5 relay in, 4 logic output, 3 GND, 2 GND, 1 +12 V.](../assets/images/control-terminal.svg)](../assets/images/control-terminal.svg)

</div>

<div class="guide-mobile" markdown>

![J5 terminal close-up](../assets/images/control-terminal-detail-1.svg)

[Open full diagram](../assets/images/control-terminal.svg) · [Full pin table](../hardware/wiring.md#j5-screw-terminal)

</div>

## Wiring examples

<div class="guide-desktop" markdown>

[![Three wiring examples: pushbutton to SWITCH+GND, dry-contact relay across pins 5 and 6, logic output and GND to a logic receiver.](../assets/images/trigger-wiring.svg)](../assets/images/trigger-wiring.svg)

</div>

<div class="guide-mobile" markdown>

- **Pushbutton (`SWITCH`):** Normally-open button between `J5` **7** and **9** (GND).
- **Relay:** Connect `J5` **5 & 6** across your device's dry-contact input. No voltage supplied.
- **Logic output:** `J5` **4** = signal, **3** = GND. Signal only—do not drive lamps or coils directly.

[Open full diagram](../assets/images/trigger-wiring.svg)

</div>

## Configure in Dragonframe

Connect your board first ([First Motor Movement](dragonframe.md)), then open **Scene → Triggers**.

!!! tip "Which Dragonframe output is which?"
    The first logic output (`LOGIC_OUT_0`) drives the **logic terminal** and lights `D27`. The second (`LOGIC_OUT_1`) drives the **relay** and lights `D26`. Dragonframe's labels can vary, so turn on each output once and watch the LEDs.

---

## 1. Pushbutton to shoot a frame

1. **Wire (power off):** Connect a normally-open, voltage-free button between **`J5` pin 7** and **pin 9** (`GND`). Never apply external voltage.
2. **Firmware:** Ensure `LOGIC_SWITCH_PIN D49` is enabled (already enabled in our [preconfigured ZIPs](firmware.md#ready-to-upload-sketches)).
3. **Dragonframe:** In **Scene → Triggers**, set the switch input action to **Shoot** (or playback).
4. **Test:** Press once and confirm `D28` lights and Dragonframe takes a single frame.

## 2. Relay output (dry contact)

Use for devices that accept a simple contact closure.

!!! danger "Low-voltage control inputs only"
    The relay pins supply **no voltage**. Do not wire mains AC power or directly switch high-current lamps on this open board.

1. **Test unattached first:** Turn on the relay output in **Scene → Triggers** and check continuity across `J5` **pins 5 & 6** with a multimeter (`D26` shows coil drive).
2. **Wire (power off):** Connect your device's two contact-input terminals to **`J5` pins 5 and 6**.
3. **Tune timing:** Set your event and hold duration in Dragonframe. Mechanical relays have switching delay—they aren't meant for rapid step pulses.

## 3. Logic output (5 V trigger / work light)

Use for devices that expect a 5 V logic-level trigger (such as an external work-light controller).

1. **Wire (power off):** Connect **`J5` pin 4** *(printed `LOG2` or `LOGIC 0`)* to the receiver's trigger input and **pin 3** (`GND`) to its signal common.
2. **Check receiver load:** The output has a **1 kΩ series resistor**, so it is for high-impedance logic inputs only—not lamps, relays, or motors.
3. **Configure & test:** Select the output that lights `D27` in **Scene → Triggers**, choose your event (or work-light mode), and verify the connected device turns on and off cleanly before shooting.
