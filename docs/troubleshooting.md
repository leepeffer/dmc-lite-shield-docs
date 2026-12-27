# Troubleshooting

!!! danger "Stop immediately if anything overheats or smells burnt"
    Disconnect USB, 12 V, and motor power. Fix the wiring fault before you replace a chip or apply power.

| Symptom | Check first | Next step |
|---|---|---|
| **No green power LED (`D11`)** | USB cable, GIGA power | Power off and reseat the shield |
| **12 V connected, but no power LED** | Polarity at `J5` pins 1 & 2, supply voltage | Remove 12 V, find any short, let the [fuse](hardware/power.md) cool |
| **Power LED on, Dragonframe won't connect** | USB **data** cable, correct port, Serial Monitor closed | Upload **both** `dmc_m7` and `dmc_m4` ([Flash Arduino](setup/firmware.md)) |
| **Blue STEP LED lights, motor doesn't move** | Motor power, driver enable, motor wiring, channel | Check cable pinout and driver input type |
| **No STEP LED when jogging** | Channel assignment, active E-stop | Check that **both** cores have [matching firmware](setup/firmware.md) |
| **Motor spins backwards** | Dragonframe axis direction | Reverse it in software—**never swap `STEP` and `DIR` wires** |
| **Motor moves wrong distance** | Driver microstepping, gear ratio, axis units | [Recalculate the scale](setup/dragonframe.md) |
| **Missed steps / rough motion** | Speed, acceleration, motor current, binding | Go slower; check power supply and driver wiring |
| **Pair of channels dead (1&2, 3&4, 5&6, or 7&8)** | Cables | [Replace the shared driver chip](hardware/driver-replacement.md) |
| **`D26` lights, relay device doesn't trigger** | Continuity across `J5` pins 5 & 6, hold duration | The device must accept a dry contact |
| **`D27` lights, logic device doesn't respond** | `J5` pin 4 and GND wiring | The 1 kΩ output cannot drive heavy loads |
| **`D28` lights, pushbutton does nothing** | `LOGIC_SWITCH_PIN` enabled in firmware (`D49`) | Check the action in **Scene → Triggers** |
| **Red E-stop LED (`D1`) looks "backwards"** | NO or NC switch | With NC, `D1` is **on** normally and **off** when stopped |
| **E-stop doesn't stop motion** | [`KILL_SWITCH` settings](setup/estop.md), `dmc_m7` upload | Keep motor power off until it works |
| **Camera doesn't trigger via `J6`** | Camera remote settings, cable | Compare the [jack wiring](hardware/wiring.md#j6-camera-remote-release) with your camera manual |

!!! tip "Testing with a multimeter"
    A multimeter cannot reliably read STEP pulses. Never short `STEP−` or `DIR−` to ground while probing.

Still stuck? See [Support](support.md).
