# Illustration Sources

This page documents how the diagrams in this manual are generated and maintained.

## Sources

- **Top view (`assets/images/board-top-source.png`):** Exported from Fusion (`V2 DIP` board). All annotated board maps and faded-context focus views overlay SVG callouts directly on these pixels.
- **3D view (`assets/images/board-isometric.png`):** Captured from Fusion's `dmc_lite_shield-DIP-v2` model.
- **Wiring & workflow diagrams:** Explanatory vector SVGs (`system-connections.svg`, `rj45-pinout.svg`, `db37-pinout.svg`, `trigger-wiring.svg`, `estop-states.svg`, `flashing-workflow.svg`).

Click any diagram in the manual to open its full-resolution image.

## Reading the diagrams

- **`J5` orientation:** Shown top-to-bottom as **pin 7 (top) down to pin 1 (bottom)**. `RELAY+` / `RELAY−` are voltage-free floating contacts.
- **Driver pin 1:** Upper-left socket corner in top-view diagrams (always verify against the physical PCB notch).
- **RJ45, DB37, and `J6`:** Logical pin/pad maps—verify connector orientation or plug continuity before wiring.
- **Mobile views:** Wide diagrams automatically switch to cropped detail views plus HTML tables on small screens, with a link to the full SVG.

## Rebuilding the SVG figures

From the repository root, run:

```bash
python3 tools/build_guide_figures.py
```

This regenerates the annotated desktop and mobile SVG figures from the source board image.
