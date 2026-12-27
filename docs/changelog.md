---
title: Changelog
description: What changed from DMC Lite Shield V1 to Rev 3 — differential motor outputs, replaceable drivers, per-axis LEDs, trigger controls, and a 12 V input.
---

# Changelog: V1 → Rev 3

Rev 3 adds **differential RJ45 motor outputs**, **socketed driver chips**, **one STEP LED per axis**, a **12 V power input**, and a **9-pin screw terminal** for power, relay, logic trigger, pushbutton, and E-stop.

!!! note "Status: December 2026"
    The Rev 3 design has passed its computer checks. No Rev 3 board has been bench-tested yet, so small details can still change.

[![Rev 3 J5 screw terminal at the right edge of the board.](assets/images/j5-3d.png)](assets/images/j5-3d.png)

## V1 vs. Rev 3 at a glance

| Feature | V1 | Rev 3 |
|---|---|---|
| RJ45 motor signals | Single-ended `STEP`/`DIR` | Differential `STEP+`/`STEP−` & `DIR+`/`DIR−` (all 8 ports) |
| Line-driver ICs | 2× soldered buffers | 4× socketed `AM26C31` PDIP-16 (2 axes per chip; no soldering) |
| Motion LEDs | 1 shared activity LED | 8 blue STEP LEDs, each with its own buffer |
| 12 V power input | None | `J5` pins 1–2, with fuse and reverse-polarity protection |
| Relay trigger | None | Dry-contact relay (`J5` pins 5–6) |
| Logic trigger | None | Buffered 5 V output (`J5` pin 4) |
| External button | None | Conditioned `SWITCH` input (`J5` pin 7) |
| Control terminal | 2-pin E-stop header | 9-pin screw terminal block (`J5`) |
| Test points | None | 3V3, GND, and 5V at the right edge |
| PCB & layout | 2-layer PCB | 4-layer PCB, vertical DB37, three mounting holes |

## What's improved

- **Works with Dragonframe's own sketch.** Motor, camera, relay, and logic pins match the `dmc-lite` defaults. You only edit the sketch to turn on [E-stop and `SWITCH`](setup/firmware.md#input-settings).
- **Differential signaling.** `STEP` and `DIR` use twisted pairs over RJ45 for better noise immunity near motor wiring. DB37 stays single-ended.
- **No-solder repairs.** If a cable fault damages a line driver, replace one socketed chip (`U1`–`U4`). See [Replacing a Driver](hardware/driver-replacement.md).
- **Separate LED buffers.** The STEP LEDs no longer take their current from the motor signal lines.
- **12 V input.** Power the GIGA and shield from a 12 V supply while USB carries data. See [12 V Power Input](hardware/power.md).
- **Clearer board text.** Terminal names, driver channels, and pin 1 marks are on the top. RJ45, DB37, and camera pinouts are on the underside.

## Upgrading from V1

!!! danger "Check V1 RJ45 cables before you use them"
    **RJ45 pins 2 and 6 changed from `GND` in V1 to active `STEP−` and `DIR−` outputs.** A V1 cable that grounds pin 2 or 6 will short the driver chips. Check your cables pin by pin before you reuse them.

1. **Move your E-stop to `J5`.** The 2-pin E-stop header is gone. Use [pins 8 and 9](setup/estop.md).
2. **Replace the firmware.** Do not use V1 pin-swapped sketches. Use our [preconfigured downloads](setup/firmware.md#ready-to-upload-sketches) or Dragonframe's own sketch.
3. **Check your enclosure.** Connector positions and mounting holes changed.
4. **Test step by step.** Follow [1. Connect Hardware](getting-started/overview.md) and [E-Stop Setup](setup/estop.md) before you shoot.
