# 1. Connect Hardware

<div class="guide-desktop" markdown>

[![System wiring: Computer via USB to GIGA + shield, STEP/DIR to external driver, separate power supply to driver and motor.](../assets/images/system-connections.svg)](../assets/images/system-connections.svg)

</div>

<div class="guide-mobile" markdown>

1. **Computer → GIGA + shield:** USB-C data cable
2. **Shield → external driver:** RJ45 or DB37 signal cable *(not both)*
3. **External driver → motor:** Motor cable
4. **Motor power supply → external driver**

[Open full diagram](../assets/images/system-connections.svg)

</div>

Check your [equipment list](prerequisites.md) and confirm that you have a Rev 2.1 board: a **9-pin** `J5` terminal, marked **`DMC Lite · Rev 2.1`**.

1. **Power everything off.** Unplug USB, 12 V, and motor power.
2. **Mount the shield on the GIGA.** Align all header pins, then press down evenly. Do not force it.
3. **Wire one axis.** Check your cable against the [pinout](../hardware/wiring.md) and your driver's manual. Set motor current and microstepping on the driver.
4. **Connect USB, with motor power off.** The green power LED must light. A [12 V supply](../hardware/power.md) is optional.
5. **[Flash the Arduino](../setup/firmware.md)** and **[connect Dragonframe](../setup/dragonframe.md)**.
6. **Test your [E-stop](../setup/estop.md)** and physical power cutoff.
7. **Jog slowly.** Clear the travel path, turn on motor power, and make a short move. Check direction, distance, and stopping before you add more axes.

Wires enter the `J5` screw terminal from the right edge:

[![3D view of the J5 screw terminal, next to motor port CH4.](../assets/images/board-j5.webp)](../assets/images/board-j5.webp)
