# Replacing a Driver

The shield uses four **socketed** line-driver ICs (`U1`–`U4`), so you can replace a damaged chip without soldering. *(These are signal driver chips on the shield—not your external motor power drivers.)*

!!! info "Exact replacement part"
    Order **Texas Instruments `AM26C31INE4`** or **`AM26C31IN`** in a **16-pin PDIP (package `N`)**.  
    Surface-mount packages (`SOIC`, `SSOP`, `TSSOP`) will **not** fit the sockets.  
    [TI part page](https://www.ti.com/product/AM26C31/part-details/AM26C31IN) · [Datasheet (PDF)](https://www.ti.com/lit/ds/symlink/am26c31.pdf)

## Socket-to-channel map

Each IC drives `STEP` and `DIR` for two channels (both RJ45 and DB37):

| Socket | Channels |
|---|---|
| `U1` | 1 & 2 |
| `U2` | 3 & 4 |
| `U3` | 5 & 6 |
| `U4` | 7 & 8 |

The channel numbers and a `1` for pin 1 are printed above each socket.

<div class="guide-desktop" markdown>

[![Driver socket map: U1 (CH1–2), U2 (CH3–4), U3 (CH5–6), U4 (CH7–8), with pin 1 at upper left.](../assets/images/driver-map.svg)](../assets/images/driver-map.svg)

</div>

<div class="guide-mobile" markdown>

![U1 and U2 socket orientation](../assets/images/driver-map-detail-1.svg)

![U3 and U4 socket orientation](../assets/images/driver-map-detail-2.svg)

**Pin 1** is at the upper-left corner in this top view—always confirm against the notch/mark on the PCB.

[Open full diagram](../assets/images/driver-map.svg)

</div>

## Fix the cause first

Before installing a new chip, unplug **all** power (USB, 12 V, and motor drivers) and check what damaged the old one—usually a shorted cable, a V1 cable grounding RJ45 pins 2/6, or miswired receiver inputs. If the socket or PCB looks scorched, contact [Support](../support.md) before powering up again.

## Replacement steps

1. **Power off and photograph.** Unplug USB, 12 V, and external drivers. Take a quick photo of the chip orientation, then verify **pin 1** against the notch/marking on the PCB (don't blindly trust how a faulty chip was inserted).
2. **Pull the old IC.** Use ESD precautions and lift the chip straight out with a DIP extractor—don't pry against nearby parts or twist one end up sharply.
3. **Seat the new IC.** Check the socket is clean and undamaged. Align **pin 1** with the PCB mark, make sure all 16 legs line up with their contacts, and press down evenly.
4. **Double-check legs.** Inspect from the side to confirm no leg bent underneath or missed the socket, and that the notch faces the right way.
5. **Test safely.** Power on via USB first (motor power **off**) and check for heat or anything unusual. Then reconnect one known-good axis and jog **both channels** on that IC slowly in both directions.
