# E-Stop Setup

!!! danger "Firmware stop only — does not cut motor power"
    `J5` pin 6 sends a **software stop request** to the Arduino. It does **not** disconnect motor power, and motors may stay energized after pulses stop. For any rig that could injure someone or drop a load, install an independent physical power cutoff.

!!! warning "First five V2 boards — swapped pinouts"
    Use the [corrected batch firmware](firmware.md#first-five-v2-boards-swapped-pinouts), which maps E-stop to **`D49`** (normally open) and `SWITCH` to **`D48`**. External `J5` wiring is unchanged.

## 1. Wire the stop switch

With power off, connect a voltage-free stop contact between **`J5` pin 6** and **GND (`J5` pin 1 or 7)**. Do not apply external voltage.

<div class="guide-desktop" markdown>

[![Normally-open vs normally-closed E-stop wiring and broken-wire behavior.](../assets/images/estop-states.svg)](../assets/images/estop-states.svg)

</div>

<div class="guide-mobile" markdown>

Wire **`J5` pin 6 → stop contact → GND (`J5` pin 1 or 7)**. No external voltage.

| Mode | Normal | Stop triggered | Broken wire |
|---|---|---|---|
| **Normally open (NO)** | Open | Closed to GND | Not detected |
| **Normally closed (NC)** | Closed to GND | Open | Triggers stop |

[Open full diagram](../assets/images/estop-states.svg)

</div>

## 2. Enable E-stop in firmware

Wiring a button alone does nothing until firmware enables it:

- **Easiest:** Upload one of our [preconfigured V2 ZIPs](firmware.md#ready-to-upload-v2-sketches) (choose NO or NC to match your switch).
- **Manual (`config.h`):** Under `#ifdef ARDUINO_ARCH_MBED_GIGA` in `dmc_m7`, uncomment:

```cpp
#define KILL_SWITCH_PIN D48
```

For a **normally-closed** switch (Dragonframe 2026 sketches), also uncomment:

```cpp
#define KILL_SWITCH_NORMALLY_CLOSED 1
```

Re-upload `dmc_m7` to **Main core** after editing.

!!! note "How the red E-stop LED (`D1`) behaves"
    `D1` lights whenever `J5` pin 6 is grounded. With a **normally-closed** switch, `D1` stays **on** during normal operation and turns **off** when stopped.

## 3. Test before running motors

Test after every firmware change or rewiring:

1. **Motor power off:** Press and release the switch. Confirm `D1` changes state and Dragonframe recognizes the stop.
2. **Broken-wire check (NC only):** Disconnect one wire and confirm the board enters a stopped state.
3. **Slow single-axis move:** With travel clear and a physical power cutoff ready, jog one axis slowly and trigger E-stop. Confirm it halts cleanly.
4. **Reset check:** Release the stop switch and confirm the rig does **not** jump or resume unexpectedly.

If `D1` changes but motors keep moving, turn off motor power and verify your `KILL_SWITCH_PIN` / `KILL_SWITCH_NORMALLY_CLOSED` setting and `dmc_m7` upload.
