# 3. First Motor Movement

Complete [Connect Hardware](../getting-started/overview.md) and [Flash Arduino](firmware.md) before starting here.

## Connect to Dragonframe

1. Plug the GIGA into your computer via USB-C and open a scene in Dragonframe. *(Close Arduino Serial Monitor first so the port isn't busy.)*
2. Go to **Scene → Connections…**
3. Click **Add Connection** and choose **dmc-lite**.
4. Assign **ArcMoco #1** (or any unused ArcMoco slot).
5. Pick the GIGA's serial port and click **Connect**.

If it won't connect, check that you used a USB **data** cable, picked the right port, closed Serial Monitor, and uploaded **both** `dmc_m7` and `dmc_m4`.

## Configure and jog one axis

1. Open the **Arc Motion Control** workspace and assign an axis to your `dmc-lite` controller and channel (`RJ45_1` = channel 1 through `RJ45_8` = channel 8; DB37 mirrors the same channels).
2. Set your axis **scale** from your motor steps, driver microstepping, and gearing:

    > **Example:** A 200-step motor at 16 microsteps = **3,200 pulses/rev**. With a 2:1 gear reduction, one output revolution = **6,400 pulses**. For linear axes, divide by travel per output revolution.

3. Start with **low speed and acceleration** and test a short move.
4. Measure the move and fine-tune scale and direction.

!!! tip "Reversing direction"
    Always reverse an axis in Dragonframe's axis settings—**never swap `STEP` and `DIR` wires**.

## Next steps

- **[E-Stop Setup](estop.md)** — Enable and test your stop switch before normal shoots.
- **[Triggers, Switches & Relay](triggers.md)** — Configure pushbuttons, relay outputs, and logic triggers in **Scene → Triggers**.
- **[Camera Remote Release](../hardware/wiring.md#j6-camera-remote-release)** — Verify your camera cable before plugging into `J6`.

!!! note "Controller limits"
    `dmc-lite` supports **8 STEP/DIR axes**. It does not include DMC crane virtualization or a physical DMX output port.
