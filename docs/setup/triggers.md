# Triggers, Switches & Relay

Use `J5` to trigger external gear from Dragonframe, or to trigger Dragonframe from a button.

| You want to… | Use on `J5` | Notes |
|---|---|---|
| Trigger a dry-contact input | **Pins 5 & 6** (`RLY IN` / `RLY OUT`) | Relay, `LOGIC_OUT_1` (`D41`); supplies no voltage |
| Trigger a 5 V logic input | **Pin 4** (logic output) + **pin 3** (`GND`) | `LOGIC_OUT_0` (`D40`), 1 kΩ series resistor |
| Trigger Dragonframe with a button | **Pin 7** (`SWITCH`) + **pin 9** (`GND`) | Normally open; pulls `D49` low |
| Trigger a camera | **`J6` jack** | See [Camera Wiring](../hardware/wiring.md#j6-camera-remote-release) |

!!! danger "Pin 1 is +12 V, not ground"
    Do not connect a button, relay, or trigger to `J5` pin 1.

<div class="guide-desktop" markdown>

[![J5 screw terminals, top to bottom: 9 GND, 8 E-stop, 7 SWITCH, 6 relay out, 5 relay in, 4 logic output, 3 GND, 2 GND, 1 +12 V.](../assets/images/control-terminal.svg)](../assets/images/control-terminal.svg)

[![Three wiring examples: pushbutton to SWITCH+GND, dry-contact relay across pins 5 and 6, logic output and GND to a logic receiver.](../assets/images/trigger-wiring.svg)](../assets/images/trigger-wiring.svg)

</div>

<div class="guide-mobile" markdown>

![J5 terminal close-up](../assets/images/control-terminal-detail-1.svg)

[Terminal diagram](../assets/images/control-terminal.svg) · [Wiring examples](../assets/images/trigger-wiring.svg) · [Pin table](../hardware/wiring.md#j5-screw-terminal)

</div>

[Connect the board to Dragonframe](dragonframe.md), then open **Scene → Triggers**. Always wire with power off.

!!! tip "Which Dragonframe output is which?"
    The first logic output drives the **logic terminal** (`D27` lights). The second drives the **relay** (`D26` lights). Labels can vary, so turn on each one and watch the LEDs.

## Pushbutton to shoot a frame

1. Connect a normally-open, voltage-free button between **pins 7 and 9**.
2. Use a [preconfigured ZIP](firmware.md#ready-to-upload-sketches), or enable `LOGIC_SWITCH_PIN D49`.
3. In **Scene → Triggers**, set the switch input to **Shoot**.
4. Press once. `D28` must light and Dragonframe must take one frame.

## Relay output (dry contact)

!!! danger "Low-voltage control inputs only"
    Do not switch mains power or high-current lamps with this relay.

1. With nothing connected, turn on the relay in Dragonframe. Check continuity across **pins 5 and 6**.
2. Connect your device's contact input to **pins 5 and 6**.
3. Set the event and hold duration. The relay is too slow for rapid pulses.

## Logic output (5 V)

1. Connect **pin 4** *(printed `LOG2` or `LOGIC 0`)* to the receiver's trigger input and **pin 3** to its signal common.
2. Use it only for high-impedance logic inputs—not lamps, relays, or motors.
3. Select the output that lights `D27`, choose your event, and test it.
