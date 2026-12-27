# Troubleshooting

!!! danger "Stop immediately if anything overheats or smells burnt"
    Disconnect USB, 12 V, and motor power right away. Find and fix the wiring fault before replacing any chip or powering back up.

| Symptom | Check first | Next step |
|---|---|---|
| **No green power LED (`D11`)** | USB cable, GIGA power, shield header alignment | Power off and inspect/reseat the shield on the GIGA |
| **12 V connected, but no power LED** | Polarity at `J5` pins 1 & 2, supply voltage | Remove 12 V, find any short, and let the [resettable fuse](hardware/power.md) cool |
| **Power LED on, Dragonframe won't connect** | USB **data** cable, correct port, Serial Monitor closed | Confirm **both** `dmc_m7` and `dmc_m4` were uploaded ([Flash Arduino](setup/firmware.md)) |
| **Blue STEP LED lights, motor doesn't move** | Motor power supply, driver enable pin, motor wiring, channel number | Verify signal cable pinout and driver input compatibility |
| **No STEP LED when jogging** | Controller/channel assignment, active E-stop, firmware | Confirm **both** cores have [matching firmware](setup/firmware.md), and that E-stop is not active |
| **Motor spins backwards** | Dragonframe axis direction setting | Flip direction in software—**never swap `STEP` and `DIR` wires** |
| **Motor moves wrong distance** | Driver microstepping, gear ratio, axis units | Measure a short move and recalculate scale ([First Motor Movement](setup/dragonframe.md)) |
| **Missed steps / rough motion** | Speed, acceleration, motor current, mechanical binding | Lower speed/accel; check power supply and driver wiring |
| **Pair of channels dead (1&2, 3&4, 5&6, or 7&8)** | Shared line-driver IC (`U1`–`U4`) or cable fault | Check cables first, then see [Replacing a Driver](hardware/driver-replacement.md) |
| **`D26` lights, relay device doesn't trigger** | Continuity across `J5` pins 5 & 6, event/hold duration | Relay supplies no voltage—confirm the receiver expects a dry contact |
| **`D27` lights, logic device doesn't respond** | `J5` pin 4 + GND wiring, receiver input threshold | The output has a 1 kΩ series resistor; heavy loads pull its voltage down |
| **`D28` lights, pushbutton does nothing** | `LOGIC_SWITCH_PIN` enabled in firmware (`D49`) | Check input action in Dragonframe **Scene → Triggers** |
| **Red E-stop LED (`D1`) looks "backwards"** | Normally-open vs. normally-closed E-stop wiring | With NC wiring, `D1` is **on** normally and turns **off** when stopped ([E-Stop Setup](setup/estop.md)) |
| **E-stop doesn't stop motion** | `KILL_SWITCH_PIN` / `KILL_SWITCH_NORMALLY_CLOSED` setting & `dmc_m7` upload | Keep motor power off until open and closed states both work |
| **Camera doesn't trigger via `J6`** | Camera remote settings and cable continuity | Compare tip/ring/sleeve with your camera manual ([Camera Wiring](hardware/wiring.md#j6-camera-remote-release)) |

!!! tip "Testing with a multimeter"
    A multimeter is great for power-off continuity and steady voltages, but it won't reliably read brief STEP pulses. Never short `STEP−` or `DIR−` to ground while probing.

Still stuck? Check [Support](support.md) for what details to send so we can help fast.
