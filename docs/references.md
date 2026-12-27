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

Written for the **V2 socketed DIP** DMC Lite Shield (October 2026 design) and checked against **Dragonframe 2026** documentation and the bundled `dmc-lite` README.

Items still being verified on physical production hardware:

- Camera jack (`J6`) plug tip/ring/sleeve mapping for specific camera cables
- Exact Dragonframe UI labels for `LOG1`/relay, `LOG2`, and camera test buttons
- Full board-level relay load and accessory +5 V current ratings
- Assembled hardware photos to supplement the current CAD diagrams
