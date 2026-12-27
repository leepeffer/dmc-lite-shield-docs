# E-Stop Setup

!!! danger "Firmware stop only — does not cut motor power"
    The E-stop input asks the Arduino to stop. Motors can stay energized. If your rig could injure someone or drop a load, install an independent physical power cutoff.

## 1. Wire the stop switch

With power off, connect a voltage-free contact between **`J5` pin 8** (`E-STOP`) and **pin 9** (`GND`). Do not apply external voltage.

!!! danger "Do not use pin 1 as ground"
    `J5` pin 1 is the **+12 V input**.

<div class="guide-desktop" markdown>

[![Normally-open vs normally-closed E-stop wiring and broken-wire behavior.](../assets/images/estop-states.svg)](../assets/images/estop-states.svg)

</div>

<div class="guide-mobile" markdown>

| Mode | Normal | Stop triggered | Broken wire |
|---|---|---|---|
| **Normally open (NO)** | Open | Closed to GND | Not detected |
| **Normally closed (NC)** | Closed to GND | Open | Triggers stop |

[Open full diagram](../assets/images/estop-states.svg)

</div>

## 2. Enable E-stop in firmware

- **Easiest:** Upload the [preconfigured ZIP](firmware.md#ready-to-upload-sketches) that matches your switch (NO or NC).
- **Manual:** In `config.h` of `dmc_m7`, under `#ifdef ARDUINO_ARCH_MBED_GIGA`, uncomment:

```cpp
#define KILL_SWITCH_PIN D48
```

For a **normally-closed** switch, also uncomment:

```cpp
#define KILL_SWITCH_NORMALLY_CLOSED 1
```

Then upload `dmc_m7` to **Main core**.

!!! note "Red E-stop LED (`D1`)"
    `D1` lights when pin 8 is grounded. With a **normally-closed** switch, it is **on** normally and **off** when stopped.

## 3. Test before running motors

Test after every firmware or wiring change:

1. **Motor power off:** Press and release the switch. `D1` must change and Dragonframe must show the stop.
2. **Broken wire (NC only):** Disconnect one wire. The board must stop.
3. **Slow move:** Clear the travel path and keep a physical power cutoff ready. Jog one axis and trigger the E-stop.
4. **Reset:** Release the switch. The rig must **not** move by itself.

If motors keep moving, turn off motor power. Check the `KILL_SWITCH` settings and the `dmc_m7` upload.
