# Illustration Sources

- **Board views (`board-top-source.png`):** Drawn from the Rev 3 board file (v23, 22 December 2026). They show pads and printed text, not fitted parts.
- **3D terminal view (`j5-3d.png`):** From the Rev 3 Fusion model.
- **`rev-2-*` images:** For the first five boards only. The script does not rebuild them.

## Reading the diagrams

- **`J5`** is shown with pin 9 at the top and pin 1 at the bottom.
- **Driver pin 1** is at the upper-left socket corner. Always check the mark on the board.
- **RJ45, DB37, and `J6`** diagrams are logical maps. Check connector orientation before wiring.

## Rebuilding the figures

From the repository root:

```bash
python3 tools/build_guide_figures.py
```
