# 005 - Camera And Video Frame Input

- Date: 2026-12-01
- Author: OpenCode agent with repo owner
- Type: decision
- Status: done
- Modules: app/capture.py, app/window.py, app/state.py, tests

## Context

The app can only open still images. The course module benefits from using
a webcam or a recorded video as an image source. Full real-time filtering
on video was considered too heavy for the current scope.

## Goal

Add two input sources without changing the existing editor flow:

- Camera: live preview in the BEFORE panel, capture a frame.
- Video file: playback with play/pause and a seek slider, capture a frame.

A captured frame becomes the editor image (original and current), so every
existing filter, histogram, and interactive tool works on it unchanged.

## Plan

### Frame source

New `app/capture.py` with one small class `FrameSource` wrapping
`cv2.VideoCapture`.

- `open_camera(index=0)`: open the default camera.
- `open_video(path)`: open a video file, read FPS and frame count.
- `read()`: return the next BGR frame or None.
- `seek_frame(index)`: set `CAP_PROP_POS_FRAMES` and read one frame.
- `close()`: release the capture.
- Properties: `active`, `is_video`, `fps`, `frame_count`.

No GUI imports. This module sits in `app/` because it is input glue, not a
pure image operation.

### Editor state

Add `EditorState.load_array(image)`. It copies the frame into original and
current and clears history. `load(path)` reuses it.

### Window

- Toolbar: add `Kamera` and `Video` buttons next to `Buka Gambar`.
- Preview bar at the bottom of the BEFORE panel, hidden until a source runs.
  Contents: play/pause, seek scale, `Ambil Frame`, `Tutup`.
- Playback uses a Tk `after` loop, no threads. Interval from video FPS,
  clamped to 15-100 ms, default 33 ms for camera. Tradeoff: a slow camera
  read can briefly block the UI, acceptable at this scope.
- Seek scale maps 0-1000 to frame index and pauses playback on change.
- `Ambil Frame` copies the latest preview frame through
  `state.load_array`, stops the preview, and refreshes all panels.
- `Tutup` releases the capture, hides the bar, and restores the BEFORE panel
  from the editor original image.
- Window close protocol releases the capture.

### Behavior rules

- Preview frame duration and seek are video-only. Camera shows play/pause
  and capture only.
- End of video pauses at the last frame, no auto-loop.
- Captured frame keeps its resolution. The viewer already downscales to fit.
- No new dependencies. OpenCV provides capture and decode.

## Verification

Result on 2026-12-01:

- pytest: 41 passed, including 4 FrameSource tests and 2 load_array tests.
- GUI smoke: synthetic video preview, pause, seek to frame 21, capture frame,
  apply negative filter, preview bar hidden, source released.
- ASCII scan: clean.

Note: a Tk Scale does not fire its `command` on programmatic `set()`, only
on user interaction, so seek smoke calls the handler directly. Real dragging
works as designed.

## Risks

- A machine without a camera must fail gracefully with a message, not crash.
- Video codecs depend on the local OpenCV build. Unsupported files show a
  clear error and leave the editor image untouched.

## References

- Context7: /opencv/opencv-python, VideoCapture usage and isOpened check.
- docs/001-modular-monolith-architecture-23-nov-2026.md for layer rules.
