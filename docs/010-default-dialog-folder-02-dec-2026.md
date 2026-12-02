# 010 - Default Dialog Folder And Media Path

- Date: 2026-12-02
- Author: OpenCode agent with repo owner
- Type: change
- Status: done
- Modules: app/window.py, tests/test_window_paths.py, AGENTS.md

## Context

File dialogs opened wherever Windows remembered the last folder, so during a
demo the owner had to navigate back to the project folder each time. The
autoload of `sample_image.jpg` also used a relative path, so launching the app
from another folder showed an empty editor.

## Goal

Start every file dialog in the project folder and load the bundled sample
image no matter which folder the app is launched from.

## Changes

- Added module level `PROJECT_ROOT = Path(__file__).resolve().parent.parent`
  in `app/window.py`.
- `Buka Gambar`, `Simpan Hasil (After)`, and `Video` dialogs now pass
  `initialdir=str(PROJECT_ROOT)`.
- Autoload uses `PROJECT_ROOT / "sample_image.jpg"` instead of a relative
  path.
- Added `tests/test_window_paths.py` to check the folder and bundled image.
- Updated the environment note in AGENTS.md.

## Verification

- pytest: 46 passed.
- GUI smoke: 16 operations, undo/reset, tools, histogram OK.
- Capture smoke: playback, pause, seek, capture, filter OK.
- Ran the app with the working directory changed to a temp folder: sample
  image still loaded, shape 1600x2560, `PROJECT_ROOT` resolved to the repo.

## Notes

The path is derived from the source file, not hardcoded, so the repo can be
cloned anywhere. If the app is frozen into an executable later, this line
needs review.

## References

- app/window.py
- AGENTS.md environment section
