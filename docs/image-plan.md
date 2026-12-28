# Illustration Sources

- **Board views (`board-*.webp`):** Views of the assembled Rev 2.1 board in Fusion (3D PCB v13, board v23, December 2026). The relay, `J5`, and DB37 contact colors are corrected to agree with the real parts.
- **`rev-2-*` images:** For the first five boards only. The script does not rebuild them.

## Reading the diagrams

- **`J5`** is shown with pin 9 at the top and pin 1 at the bottom.
- **Driver pin 1** is at the upper-left socket corner. Always check the mark on the board.
- **RJ45, DB37, and `J6`** diagrams are logical maps. Check connector orientation before wiring.

## Rebuilding the figures

Run `tools/capture_board_fusion.py` in Fusion. Then, from the repository root:

```bash
uv run --with pillow --with numpy --with scipy python tools/prepare_board_images.py CAPTURE_DIR
uv run --with pillow python tools/build_guide_figures.py
```
