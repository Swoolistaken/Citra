# 008 - Move Clip Note Out Of The Plot

- Date: 2026-12-01
- Author: OpenCode agent with repo owner
- Type: change
- Status: done
- Modules: app/histogram_panel.py

## Context

Doc 007 added a `puncak dipotong` note above each axes. At the real panel
size the note overlapped the panel title, as the owner showed in a screenshot.

## Goal

Keep the clipping notice without covering the title or the bars.

## Changes

- Removed the per axes note.
- Added one figure level note in the bottom margin of the figure, left
  aligned, created once in `__init__` and updated through `set_text`.
- Text when clipped: `Skala Y dipotong: bin melebihi batas atas`.

## Verification

- Rendered the real panel at 150 percent UI scale: titles clear, note sits in
  the bottom margin under the x tick labels, no overlap.
- pytest: 44 passed.
- GUI smoke: 16 operations, undo/reset, tools, histogram OK.

## References

- docs/007-bar-histogram-clipped-linear-01-dec-2026.md
