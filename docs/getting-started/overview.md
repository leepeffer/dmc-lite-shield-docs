# 1. Connect Hardware

<div class="guide-desktop" markdown>

[![System wiring: Computer via USB to GIGA + shield, STEP/DIR to external driver, separate power supply to driver and motor.](../assets/images/system-connections.svg)](../assets/images/system-connections.svg)

</div>

<div class="guide-mobile" markdown>

1. **Computer → GIGA + shield:** USB-C data cable for Dragonframe.
2. **Shield → external driver:** STEP/DIR signal cable (RJ45 or DB37).
3. **External driver → motor:** Motor winding cable.
4. **Motor power supply → external driver:** Separate power per the driver's manual. The shield does not power motors.

[Open full diagram](../assets/images/system-connections.svg)

</div>

## Setup steps

Before you begin, check your [equipment list](prerequisites.md) and confirm your board is the **V2 socketed DIP** version.

1. **Power everything off.** Unplug USB, GIGA power, and motor-driver power.
2. **Mount the shield on the GIGA.** Align all header pins carefully—check for offset or bent pins, then press down evenly without forcing.
3. **Wire one test axis.** Check your cable against the [RJ45 or DB37 pinout](../hardware/wiring.md) and your driver's manual. Set motor current and microstepping on the driver.
4. **Connect USB (keep motor power off).** Plug the GIGA into your computer with a USB-C data cable and confirm the green power LED lights up.
5. **Flash firmware & connect Dragonframe.** Follow [Flash Arduino](../setup/firmware.md) and [First Motor Movement](../setup/dragonframe.md).
6. **Test E-stop, then jog slowly.** Configure and test your [E-stop](../setup/estop.md) and physical power cutoff. Clear the travel path, turn on motor power, and jog one axis slowly over a short distance. Verify direction, distance, and stopping before adding more axes or [triggers](../setup/triggers.md).

!!! note "Channel LEDs show signals, not motion"
    A lit blue STEP LED means the shield is sending step pulses—not that the motor moved to its target position.

## 3D board view

[![Three-quarter CAD view showing motor ports, J5 terminal block, socketed drivers, and DB37.](../assets/images/board-isometric-view.svg)](../assets/images/board-isometric-view.svg)
