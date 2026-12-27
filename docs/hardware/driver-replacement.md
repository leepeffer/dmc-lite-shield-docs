# Replacing a Driver

Four **socketed** chips (`U1`–`U4`) send the motor signals. You can replace one without soldering.

!!! info "Replacement part"
    **Texas Instruments `AM26C31INE4`** or **`AM26C31IN`**, **16-pin PDIP (package `N`)**. Surface-mount versions will **not** fit.  
    [TI part page](https://www.ti.com/product/AM26C31/part-details/AM26C31IN) · [Datasheet (PDF)](https://www.ti.com/lit/ds/symlink/am26c31.pdf)

## Socket-to-channel map

| Socket | Channels (RJ45 and DB37) |
|---|---|
| `U1` | 1 & 2 |
| `U2` | 3 & 4 |
| `U3` | 5 & 6 |
| `U4` | 7 & 8 |

<div class="guide-desktop" markdown>

[![Driver socket map: U1 (CH1–2), U2 (CH3–4), U3 (CH5–6), U4 (CH7–8), with pin 1 at upper left.](../assets/images/driver-map.svg)](../assets/images/driver-map.svg)

</div>

<div class="guide-mobile" markdown>

![U1 and U2 socket orientation](../assets/images/driver-map-detail-1.svg)

![U3 and U4 socket orientation](../assets/images/driver-map-detail-2.svg)

[Open full diagram](../assets/images/driver-map.svg)

</div>

## Fix the cause first

Look for a shorted cable, a V1 cable that grounds RJ45 pins 2 or 6, or incorrect receiver wiring. If the socket or board looks burnt, contact [Support](../support.md) before you apply power.

## Replacement steps

1. **Power off.** Unplug USB, 12 V, and motor drivers. Photograph the chip.
2. **Remove the old chip.** Use ESD precautions. Lift it straight out with a DIP extractor.
3. **Fit the new chip.** Align **pin 1** with the mark on the board, not with the old chip. Line up all 16 legs and press down evenly.
4. **Check the legs.** None must be bent or outside the socket.
5. **Test.** With motor power **off**, connect USB and check for heat. Then slowly jog **both channels** of that chip in both directions.
