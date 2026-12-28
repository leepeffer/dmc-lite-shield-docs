# References

| Resource | What it covers |
|---|---|
| [Dragonframe Support & Manuals](https://www.dragonframe.com/support/) | User guide |
| [Dragonframe Downloads](https://www.dragonframe.com/downloads/) | Software and `dmc-lite` sketches |
| [Dragonframe Camera Support](https://www.dragonframe.com/camera-support/) | Camera USB setup |
| [DMC-32 Guide v1.3 (PDF)](https://www.dragonframe.com/download/DMC32-1.3.pdf) | The shield's RJ45 pinout is the same. Its DB37 uses the same pins for 8 channels, not 16 |
| [TI AM26C31 Part Page](https://www.ti.com/product/AM26C31/part-details/AM26C31IN) | Driver chip ordering |
| [TI AM26C31 Datasheet (PDF)](https://www.ti.com/lit/ds/symlink/am26c31.pdf) | Driver chip pinout and limits |
| [Arduino GIGA R1 WiFi Docs](https://docs.arduino.cc/hardware/giga-r1-wifi/) | Host board setup and recovery |

## 3D printed case (V1)

This case fits the **V1 board only**. It does not fit Rev 2.1.

| Part | File |
|---|---|
| Top | [DMC Lite V4 Top (STL)](https://www.dmclite.com/case/DMC%20Lite%20V4%20Top.stl) |
| Base | [DMC Lite V4 Base (STL)](https://www.dmclite.com/case/DMC%20Lite%20V4%20Base.stl) |

*"V4" in the file names is not the board version.*

## About this manual

Pins were checked against the **Dragonframe 2027** `dmc-lite` sketch. Not yet checked on a physical Rev 2.1 board:

- 12 V input, and changeover between USB and 12 V
- Dragonframe labels for the logic output, relay, and camera test buttons
- Relay load and +5 V accessory current ratings
