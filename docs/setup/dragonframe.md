# 3. First Motor Movement

First, complete [Connect Hardware](../getting-started/overview.md) and [Flash Arduino](firmware.md).

## Connect to Dragonframe

1. Close Arduino Serial Monitor. Connect the GIGA by USB-C and open a Dragonframe scene.
2. Go to **Scene → Connections…**
3. Click **Add Connection** and choose **dmc-lite**.
4. Assign an unused slot, such as **ArcMoco #1**.
5. Pick the GIGA's serial port and click **Connect**.

If it won't connect, see [Troubleshooting](../troubleshooting.md).

## Configure and jog one axis

1. In the **Arc Motion Control** workspace, assign an axis to your `dmc-lite` controller and channel. `RJ45_1` is channel 1; DB37 uses the same channel numbers.
2. Set the axis **scale** from motor steps, microstepping, and gearing.

    > **Example:** 200 steps × 16 microsteps = **3,200 pulses/rev**. With 2:1 gearing: **6,400 pulses**. For linear axes, divide by travel per output revolution.

3. Set **low speed and acceleration**, then make a short move.
4. Measure the move. Adjust scale and direction.

!!! tip "Reversing direction"
    Reverse the axis in Dragonframe. **Never swap `STEP` and `DIR` wires.**

Next: [E-Stop Setup](estop.md) and [Triggers, Switches & Relay](triggers.md).
