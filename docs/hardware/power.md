# 12 V Power Input

The 12 V input is **optional**. USB alone can power the board. Use 12 V when you want the GIGA and shield to have their own supply while USB carries data to Dragonframe.

!!! danger "Regulated 12 V DC only"
    - **Never connect 24 V.** The surge protection starts to conduct at about 16 V, and a higher voltage can damage it.
    - **Never connect your motor supply.** Use a separate 12 V supply for the board.
    - **Check polarity with a meter** before you connect the wires.

## Connect it

1. Disconnect USB, the 12 V supply, and motor power.
2. Connect the supply **positive** to **`J5` pin 1** (`+12V`).
3. Connect the supply **negative** to **`J5` pin 2** (`GND`).
4. Turn on the 12 V supply. Make sure that the green power LED (`D11`) lights.
5. Connect USB for Dragonframe. The 12 V supply does not replace the data cable.

| Item | Value |
|---|---|
| Supply | Regulated 12 V DC |
| Printed limit | 15 V maximum, 1 A |
| Protection | Resettable fuse, reverse-polarity diode, surge suppressor |
| Feeds | GIGA `VIN` |
| Ground | Shared with USB and all shield signals |

The input powers the GIGA and shield. It does **not** power motors.

## Test points

Three small plated holes at the right edge let you check the supplies with a multimeter:

| Label | Expected |
|---|---|
| `3V3` | 3.3 V |
| `5V` | 5 V |
| `GND` | Meter negative |

Measure the incoming 12 V at `J5` pin 1. Do not use the test points to power other equipment.

**Fuse tripped?** Remove 12 V, find the short, and wait for the fuse to cool. It resets by itself.
