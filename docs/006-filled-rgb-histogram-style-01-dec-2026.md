# 006 - Filled RGB Histogram Style

- Date: 2026-12-01
- Author: OpenCode agent with repo owner
- Type: change
- Status: done
- Modules: app/histogram_panel.py

## Context

The histogram curves were thin outlines with faint fills. The course reference
shows filled, overlapping RGB areas on one chart. Owner asked to match that
style while keeping the BEFORE/AFTER pair, the shared symlog scale from doc
003, and the dark theme.

## Goal

Filled overlapping channel areas, two panels, identical Y scale, no legend.

## Changes

- Each channel is drawn with `fill_between(step="mid", alpha=0.5)` plus a
  1.1 px `step` outline.
- Draw order red, green, blue, so the blue area sits on top.
- `ax.set_axisbelow(True)` puts the grid behind the fills.
- Shared dynamic Y max and symlog scale unchanged from doc 003.
- No legend, per doc 004.

## Verification

- Rendered `HistogramPanel` to PNG with `sample_image.jpg` and an
  `auto_contrast` result. Both axes report the same ylim, fills render as
  expected, AFTER shows distinct red and blue regions.
- pytest: 41 passed.
- GUI smoke: 16 operations, undo/reset, tools, histogram OK.
- ASCII scan clean.

Note: the sample image has near-equal R, G, B curves, so its fills blend
into one tone. That is correct overlap, not a bug. Color photographs show
distinct per-channel areas like the reference.

## References

- docs/003-histogram-shared-log-scale-23-nov-2026.md
- docs/004-remove-histogram-legend-23-nov-2026.md
