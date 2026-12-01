# 009 - Video Preview Froze On The First Frame

- Date: 2026-12-02
- Author: OpenCode agent with repo owner
- Type: change
- Status: done
- Modules: app/window.py

## Context

The owner reported that the video preview froze on the first frame for PC
MP4 and MKV files. Synthetic clips played fine in automated checks.

## Root Cause

The seek slider was a `tk.Scale` with `command=self.on_seek`. Playback updates
the slider every frame with `seek_scale.set(...)`. When the window is visible,
Tk invokes the Scale command for a programmatic `set`, so `on_seek` ran on
every frame, seeked back to the reported position, set `preview_playing` to
False, and paused playback. The guard flag was already reset by then, so it
did not help.

Earlier smoke tests hid the window with `root.withdraw()`, where the command
did not fire, so the bug slipped through.

## Changes

- Removed the `command` option from the seek slider.
- Seek now binds to `<ButtonRelease-1>` through `_on_seek_release`, so only
  mouse action moves the video. Programmatic updates are silent.
- Removed the now unneeded `_seeking` flag.
- Distinguish end of file from a decode failure in the status bar.
- Disable the slider when the container reports no frame count.

## Verification

- Real H.264 MP4 with a visible window: 53 frames advanced in 2 seconds,
  playback stayed active, slider tracked position.
- Seek by slider: position 500 mapped to frame 201, frame rendered.
- Capture frame: editor image set to 360x640, preview closed, filter applied.
- Decode check: H.264, HEVC, and AV1 samples all read every frame.
- pytest: 44 passed. GUI smoke and capture smoke pass.

## References

- docs/005-camera-and-video-input-01-dec-2026.md
