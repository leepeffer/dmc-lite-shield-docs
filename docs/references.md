# References

## External manuals & datasheets

| Resource | What it covers |
|---|---|
| [Dragonframe Support & Manuals](https://www.dragonframe.com/support/) | User guide *(see Motion Control & Scene → Triggers chapters)* |
| [Dragonframe Downloads](https://www.dragonframe.com/downloads/) | Software and bundled `dmc-lite` sketches/README |
| [Dragonframe Camera Support](https://www.dragonframe.com/camera-support/) | Camera USB setup and capture settings |
| [DMC-32 Guide v1.3 (PDF)](https://www.dragonframe.com/download/DMC32-1.3.pdf) | Related RJ45/DB37 conventions *(not this shield's electrical spec)* |
| [TI AM26C31 Part Page](https://www.ti.com/product/AM26C31/part-details/AM26C31IN) | Confirms `AM26C31IN` / `AM26C31INE4` PDIP-16 ordering equivalence |
| [TI AM26C31 Datasheet (PDF)](https://www.ti.com/lit/ds/symlink/am26c31.pdf) | Pinout, package dimensions, and electrical limits |
| [Arduino GIGA R1 WiFi Docs](https://docs.arduino.cc/hardware/giga-r1-wifi/) | Host board setup, power, and bootloader recovery |

## About this manual

Written for the **Rev 3** DMC Lite Shield (December 2026 design). Pins were checked against the `dmc-lite` sketch supplied with **Dragonframe 2027**.

Not yet checked on a physical Rev 3 board:

- 12 V input operation, and changeover between USB and 12 V
- Exact Dragonframe UI labels for the logic output, relay, and camera test buttons
- Relay load and accessory +5 V current ratings
- Assembled hardware photos to replace the current drawings
