"""Sumber frame kamera dan berkas video memakai OpenCV VideoCapture."""
import sys

import cv2


class FrameSource:
    """Membungkus kamera atau video sebagai sumber frame BGR. Tanpa GUI."""

    def __init__(self):
        self.capture = None
        self.is_video = False
        self.fps = 0.0
        self.frame_count = 0

    @property
    def active(self):
        """True selama sumber terbuka dan siap dibaca."""
        return self.capture is not None and self.capture.isOpened()

    def open_camera(self, index=0):
        """Buka kamera. True jika berhasil."""
        self.close()
        cap = None
        if sys.platform == "win32":
            cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
            if not cap.isOpened():
                cap.release()
                cap = None
        if cap is None:
            cap = cv2.VideoCapture(index)
        if not cap.isOpened():
            cap.release()
            return False
        self.capture = cap
        self.is_video = False
        self.fps = 0.0
        self.frame_count = 0
        return True

    def open_video(self, path):
        """Buka berkas video. True jika berhasil."""
        self.close()
        cap = cv2.VideoCapture(path)
        if not cap.isOpened():
            cap.release()
            return False
        self.capture = cap
        self.is_video = True
        self.fps = float(cap.get(cv2.CAP_PROP_FPS) or 0.0)
        self.frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT) or 0)
        return True

    def read(self):
        """Baca frame berikutnya. None jika habis atau gagal."""
        if not self.active:
            return None
        ok, frame = self.capture.read()
        return frame if ok else None

    def seek_frame(self, index):
        """Pindah ke indeks frame tertentu lalu baca frame itu."""
        if not self.active:
            return None
        self.capture.set(cv2.CAP_PROP_POS_FRAMES, int(index))
        return self.read()

    def current_frame_index(self):
        """Perkiraan indeks frame saat ini menurut OpenCV."""
        if not self.active:
            return 0
        return int(self.capture.get(cv2.CAP_PROP_POS_FRAMES))

    def close(self):
        """Lepaskan kamera atau video yang sedang terbuka."""
        if self.capture is not None:
            self.capture.release()
        self.capture = None
        self.is_video = False
        self.fps = 0.0
        self.frame_count = 0
