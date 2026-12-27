# Specifications

Applies to the **Rev 3** DMC Lite Shield.

| Feature | Details |
|---|---|
| Host board | Arduino GIGA R1 WiFi |
| Motion channels | 8 STEP/DIR axes *(up to 50 kHz sketch STEP rate)* |
| RJ45 outputs (8×) | Differential 5 V `STEP+`/`STEP−` and `DIR+`/`DIR−` |
| DB37 output (1×) | Single-ended 5 V `STEP+` and `DIR+` (same 8 channels) |
| Line-driver ICs | 4× socketed TI `AM26C31INE4` / `AM26C31IN` (16-pin PDIP, 2 axes per chip) |
| Screw terminal (`J5`) | 9 pins, 3.5 mm pitch: 12 V input, logic output, dry-contact relay, `SWITCH`, E-stop, GND |
| Camera jack (`J6`) | 2.5 mm (`SJ-2523-SMT-TR`), isolated meter and shutter contacts |
| Power | From the GIGA by USB, or regulated 12 V DC at `J5`; **no motor-power output** |
| 12 V protection | Resettable fuse, reverse-polarity diode, surge suppressor |
| Test points | 3V3, GND, 5V |
| Board | 76 × 96.7 mm, 4 layers, three 3.3 mm mounting holes |
| Status LEDs | Power, 8× STEP activity, relay, logic output, `SWITCH`, E-stop |

## Good to know

- **Logic levels:** Line drivers and the logic output run from 5 V (the logic output has a 1 kΩ series resistor); GIGA GPIO pins are 3.3 V.
- **+5 V accessory pins:** Available on RJ45 and DB37 for light signaling accessories only—never use them to power motors or back-feed voltage into the shield.
- **Controller scope:** Supports 8 STEP/DIR axes. Does **not** include crane virtualization or physical DMX output.
- **Firmware options:** `SWITCH` and E-stop must be enabled in firmware (already enabled in our [preconfigured ZIPs](../setup/firmware.md#ready-to-upload-sketches)).

See [Wiring & Connections](wiring.md) for all pinouts.
