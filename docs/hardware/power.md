# 12 V Power Input

The 12 V input is **optional**. It powers the GIGA and shield while USB carries data. USB alone also works.

!!! danger "Regulated 12 V DC only"
    - **Never connect 24 V.** It can damage the input protection.
    - **Never connect your motor supply.** Use a separate 12 V supply.
    - **Check polarity with a meter** before you connect the wires.

## Connect it

1. Disconnect USB, the 12 V supply, and motor power.
2. Connect **positive** to **`J5` pin 1** (`+12V`).
3. Connect **negative** to **`J5` pin 2** (`GND`).
4. Turn on the 12 V supply. The green power LED (`D11`) must light.
5. Connect USB for Dragonframe.

| Item | Value |
|---|---|
| Supply | Regulated 12 V DC |
| Printed limit | 15 V maximum, 1 A |
| Protection | Resettable fuse, reverse-polarity diode, surge suppressor |
| Feeds | GIGA `VIN` *(not the motors)* |
| Ground | Shared with USB and all shield signals |

**Fuse tripped?** Remove 12 V, find the short, and let the fuse cool. It resets by itself.

## Test points

Use the `3V3`, `5V`, and `GND` holes at the right edge to check voltages with a multimeter. Do not power other equipment from them.
