---
title: Changelog
description: Compare DMC Lite Shield V1 and V2 — differential motion outputs, replaceable drivers, per-axis LEDs, and expanded trigger controls.
---

# Changelog: V1 → V2

V2 upgrades the original 8-axis shield with **differential RJ45 motor outputs**, **socketed replaceable driver chips**, **per-axis STEP LEDs**, and a **7-pin control terminal** for relay, logic trigger, pushbutton, and E-stop.

[![V2 DMC Lite Shield isometric view.](assets/images/board-isometric.png)](assets/images/board-isometric.png)

## V1 vs. V2 at a glance

| Feature | V1 | V2 (socketed DIP) |
|---|---|---|
| RJ45 motor signals | Single-ended `STEP`/`DIR` | Differential `STEP+`/`STEP−` & `DIR+`/`DIR−` (all 8 ports) |
| Line-driver ICs | 2× soldered buffers | 4× socketed `AM26C31` PDIP-16 (2 axes per chip; no soldering) |
| Motion LEDs | 1 shared activity LED | 8 individual blue STEP LEDs |
| Relay trigger | None | `LOG1`-driven dry-contact relay (`J5` pins 3–4) |
| Logic trigger | None | Buffered 5 V `LOG2` output (`J5` pin 2) |
| External button | None | Conditioned `SWITCH` input (`J5` pin 5) |
| Control terminal | 2-pin E-stop header | 7-pin screw terminal block (`J5`) |
| PCB & layout | 2-layer PCB | 4-layer PCB (dedicated GND/+5 V planes), vertical DB37 |

## What's improved under the hood

- **Differential signaling:** TI `AM26C31` drivers send paired `STEP+`/`STEP−` and `DIR+`/`DIR−` signals over RJ45 twisted pairs for better noise immunity near motor wiring. DB37 stays single-ended.
- **No-solder repairs:** If a cable short damages a line driver, pop out the affected socketed IC (`U1`, `U2`, `U5`, or `U6`) and drop in a TI `AM26C31IN` / `AM26C31INE4` (16-pin PDIP). See [Replacing a Driver](hardware/driver-replacement.md).
- **Per-axis visibility:** Individual STEP LEDs plus dedicated Relay, `LOG2`, `SWITCH`, and E-stop LEDs make debugging fast. See [LED Indicators](hardware/indicators.md).
- **Standardized GIGA pinout:** Aligned with Dragonframe's standard `dmc-lite` GIGA mapping *(note: the first five V2 boards have swapped pins and use the [corrected batch ZIP](setup/firmware.md#first-five-v2-boards-swapped-pinouts))*.
- **Pull-down resistors & input conditioning:** Pull-downs keep STEP/DIR defined during boot; `SWITCH` has filtering and Schmitt-trigger buffering.

## Upgrading from V1

!!! danger "Check V1 RJ45 cables before plugging into V2"
    **RJ45 pins 2 and 6 changed from `GND` in V1 to active `STEP−` and `DIR−` outputs in V2.** A V1 cable that grounds pins 2 or 6 will short V2's driver chips. Verify your cables pin-by-pin before reusing them.

1. **Rewire controls to `J5`.** The old 2-pin E-stop header is replaced by the 7-pin `J5` terminal block ([Wiring & Connections](hardware/wiring.md)).
2. **Use V2 firmware.** Do not carry over V1 pin-swapped sketches. Use our [preconfigured V2 downloads](setup/firmware.md#ready-to-upload-v2-sketches) or enable `KILL_SWITCH_PIN` / `LOGIC_SWITCH_PIN` in `config.h`.
3. **Check enclosure fit.** Board outline and GIGA headers match V1, but connector positions and mounting holes changed.
4. **Re-test step-by-step.** Follow [1. Connect Hardware](getting-started/overview.md) and [E-Stop Setup](setup/estop.md) before shooting.
