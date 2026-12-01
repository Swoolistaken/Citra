"""Tes FrameSource memakai video sintetis, tanpa kamera dan tanpa GUI."""
import cv2
import numpy as np
import pytest

from app.capture import FrameSource

FRAME_COUNT = 10


@pytest.fixture
def video_path(tmp_path):
    """Tulis klip AVI kecil dengan gradasi nilai per frame."""
    path = str(tmp_path / "klip.avi")
    writer = cv2.VideoWriter(path, cv2.VideoWriter_fourcc(*"MJPG"), 10.0, (32, 24))
    assert writer.isOpened(), "encoder MJPG tidak tersedia di build OpenCV ini"
    for i in range(FRAME_COUNT):
        writer.write(np.full((24, 32, 3), i * 20, dtype=np.uint8))
    writer.release()
    return path


def test_open_video_membaca_frame(video_path):
    source = FrameSource()
    assert source.open_video(video_path)
    assert source.active
    assert source.is_video
    assert source.frame_count == FRAME_COUNT

    frame = source.read()
    assert frame is not None
    assert frame.shape == (24, 32, 3)
    assert frame.dtype == np.uint8
    source.close()


def test_seek_frame_mengubah_posisi(video_path):
    source = FrameSource()
    assert source.open_video(video_path)
    assert source.read() is not None
    frame = source.seek_frame(5)
    assert frame is not None
    assert source.current_frame_index() >= 5
    source.close()


def test_close_melepas_sumber(video_path):
    source = FrameSource()
    assert source.open_video(video_path)
    source.close()
    assert not source.active
    assert source.read() is None
    assert source.seek_frame(0) is None


def test_buka_video_tidak_valid_gagal(tmp_path):
    source = FrameSource()
    assert not source.open_video(str(tmp_path / "tidak_ada.mp4"))
    assert not source.active
