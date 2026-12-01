"""Tes logika batas Y histogram bersama, tanpa membuka jendela."""
import numpy as np

from app.histogram_panel import HistogramPanel


def _hists(b_values, r_spike=None):
    hist = {c: np.zeros(256, dtype=np.float32) for c in "rgb"}
    hist["b"][: len(b_values)] = b_values
    if r_spike is not None:
        hist["r"][255] = r_spike
    return hist


def test_batas_sama_untuk_citra_normal():
    before = _hists([100, 200, 150])
    after = _hists([50, 90, 120])
    ymax, clipped = HistogramPanel._shared_ymax(before, after)
    assert ymax == 200
    assert not clipped


def test_spike_ekstrem_dipotong():
    before = _hists([100] * 256, r_spike=1000000)
    after = _hists([50] * 256)
    ymax, clipped = HistogramPanel._shared_ymax(before, after)
    assert clipped
    assert ymax < 1000000


def test_tanpa_piksel_tetap_positif():
    kosong = {c: np.zeros(256, dtype=np.float32) for c in "rgb"}
    ymax, clipped = HistogramPanel._shared_ymax(kosong, kosong)
    assert ymax >= 1.0
    assert not clipped
