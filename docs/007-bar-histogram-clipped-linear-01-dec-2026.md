# 007 - Bar Histogram With Clipped Linear Scale

- Date: 2026-12-01
- Author: OpenCode agent with repo owner
- Type: change
- Status: done
- Modules: app/histogram_panel.py, tests/test_histogram_panel.py

## Context

The filled area style from doc 006 still looked like a solid block because
the symlog axis fills the whole height on images with a broad plateau. The
owner asked for a bar graph like the course reference, and the reference uses
a linear count axis. A plain linear axis is unusable on the sample image:
42 percent of pixels sit in the white bin (1.73M counts), so every other bin
is under 3 percent of the height.

## Goal

Bar histogram, linear axis, readable shape, identical scale for BEFORE and
AFTER.

## Changes

- Draw each intensity as a bar (`ax.bar`, width 1.0, alpha 0.5, thin dark
  edge). Red, green, blue in that order so blue is in front.
- Linear Y axis, shared max across both panels and all six channel histograms.
- Auto clamp: when the tallest bin is more than 5x the 99th percentile of
  nonzero bins, the Y max becomes that percentile. Bars above it are cut at
  the top and the panel shows `puncak dipotong` (peak clipped).
- Normal images are not clamped, so they keep the full linear range.
- Added `tests/test_histogram_panel.py` for the shared limit helper.

## Verification

- pytest: 44 passed.
- GUI smoke: 16 operations, undo/reset, tools, histogram OK.
- Capture smoke OK.
- Rendered the real panel at 150 percent UI size: bars visible, linear
  0-50000 axis, BEFORE and AFTER identical limits, clipped spikes marked.

## Notes

This replaces the symlog choice from doc 003. The clamp only triggers on
spiky images such as scans with a white background. The absolute maximum of
a clipped bin is not shown; the marker tells the reader it was cut.

## References

- docs/003-histogram-shared-log-scale-23-nov-2026.md
- docs/006-filled-rgb-histogram-style-01-dec-2026.md
