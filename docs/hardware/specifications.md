# Specifications

| Feature | Rev 2.1 |
|---|---|
| Host board | Arduino GIGA R1 WiFi |
| Motion channels | 8 STEP/DIR axes *(up to 50 kHz sketch STEP rate)* |
| RJ45 outputs (8×) | Differential 5 V `STEP+`/`STEP−` and `DIR+`/`DIR−` |
| DB37 output (1×) | Single-ended 5 V `STEP+` and `DIR+` (same 8 channels; [not for use with RJ45 at the same time](wiring.md#one-connector-type)) |
| Line-driver ICs | 4× socketed TI `AM26C31INE4` / `AM26C31IN` (16-pin PDIP) |
| Screw terminal (`J5`) | 9 pins, 3.5 mm pitch |
| Logic output | 5 V, 1 kΩ series resistor |
| Camera jack (`J6`) | 2.5 mm (`SJ-2523-SMT-TR`), isolated contacts |
| Power | USB, or regulated 12 V DC at `J5`; **no motor-power output** |
| 12 V protection | Resettable fuse, reverse-polarity diode, surge suppressor |
| +5 V accessory pins | RJ45 and DB37; light signaling loads only. Do not feed voltage in. |
| GIGA GPIO | 3.3 V |
| Test points | 3V3, GND, 5V |
| Board | 76 × 96.7 mm, 4 layers, three 3.3 mm mounting holes |
| Not included | Crane virtualization, physical DMX output |

See [Wiring & Connections](wiring.md) for pinouts.
