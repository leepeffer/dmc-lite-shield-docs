---
title: Changelog
description: What changed from DMC Lite Shield V1 to Rev 2.1 — differential motor outputs, replaceable drivers, per-axis LEDs, trigger controls, and a 12 V input.
---

# Changelog: V1 → Rev 2.1

!!! note "Status: December 2026"
    No Rev 2.1 board has been bench-tested yet. Small details can still change.

[![Rev 2.1 J5 screw terminal at the right edge of the board.](assets/images/board-j5.webp)](assets/images/board-j5.webp)

| Feature | V1 | Rev 2.1 |
|---|---|---|
| RJ45 motor signals | Single-ended `STEP`/`DIR` | Differential `STEP+`/`STEP−` & `DIR+`/`DIR−` |
| Line-driver ICs | 2× soldered buffers | 4× [replaceable](hardware/driver-replacement.md) `AM26C31` (2 axes each) |
| Motion LEDs | 1 shared LED | 1 STEP LED per axis, separately buffered |
| [12 V input](hardware/power.md) | None | `J5` pins 1–2, protected |
| Relay trigger | None | Dry-contact relay (`J5` pins 5–6) |
| Logic trigger | None | 5 V output (`J5` pin 4) |
| External button | None | `SWITCH` input (`J5` pin 7) |
| Control terminal | 2-pin E-stop header | 9-pin screw terminal (`J5`) |
| Test points | None | 3V3, GND, 5V |
| PCB | 2-layer | 4-layer, vertical DB37, three mounting holes |
| Firmware | Pin-swapped sketch | Dragonframe's own `dmc-lite` sketch works unchanged *(E-stop and `SWITCH` are off by default)* |

## Upgrading from V1

!!! danger "Check V1 RJ45 cables before you use them"
    **RJ45 pins 2 and 6 changed from `GND` to active `STEP−` and `DIR−` outputs.** A V1 cable that grounds them will short the driver chips. Check each cable pin by pin.

1. **Move your E-stop to `J5`.** Use [pins 8 and 9](setup/estop.md).
2. **Replace the firmware.** Do not use V1 sketches. See [Flash Arduino](setup/firmware.md).
3. **Check your enclosure.** Connector positions and mounting holes changed. The [V1 3D printed case](references.md#3d-printed-case-v1) does not fit Rev 2.1.
4. **Test before you shoot.** Start with [Connect Hardware](getting-started/overview.md).
