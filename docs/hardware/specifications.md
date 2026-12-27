# Specifications

Applies to the **V2 socketed DIP** DMC Lite Shield.

| Feature | Details |
|---|---|
| Host board | Arduino GIGA R1 WiFi |
| Motion channels | 8 STEP/DIR axes *(up to 50 kHz sketch STEP rate)* |
| RJ45 outputs (8×) | Differential 5 V `STEP+`/`STEP−` and `DIR+`/`DIR−` |
| DB37 output (1×) | Single-ended 5 V `STEP+` and `DIR+` (same 8 channels) |
| Line-driver ICs | 4× socketed TI `AM26C31INE4` / `AM26C31IN` (16-pin PDIP, 2 axes per chip) |
| Control terminal (`J5`) | GND, `LOG2`, dry-contact relay (`LOG1`), `SWITCH`, E-stop, GND |
| Camera jack (`J6`) | 2.5 mm (`SJ-2523-SMT-TR`), isolated meter and shutter contacts |
| Power | Powered from GIGA rails; **no motor-power output** |
| Status LEDs | Power, 8× STEP activity, Relay (`LOG1`), `LOG2`, `SWITCH`, E-stop |

## Good to know

- **Logic levels:** Line drivers and `LOG2` run from a 5 V supply (`LOG2` has a 1 kΩ series resistor); GIGA GPIO pins are 3.3 V.
- **+5 V accessory pins:** Available on RJ45 and DB37 for light signaling accessories only—never use them to power motors or back-feed voltage into the shield.
- **Controller scope:** Supports 8 STEP/DIR axes. Does **not** include crane virtualization or physical DMX output.
- **Firmware options:** `SWITCH` and E-stop must be enabled in firmware (already enabled in our [preconfigured V2 ZIPs](../setup/firmware.md#ready-to-upload-v2-sketches)).

See [Wiring & Connections](wiring.md) for all pinouts.
