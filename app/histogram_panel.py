"""Panel grafik histogram RGB (before vs after) memakai matplotlib."""
import tkinter as tk

import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

from core.histogram import compute_rgb_histograms

# Skala Y dipotong hanya jika satu bin jauh lebih tinggi dari mayoritas,
# misalnya latar putih pada hasil scan. Rasio ini menentukan kapan dipotong.
SPIKE_RATIO = 5.0
SPIKE_PERCENTILE = 99.0


class HistogramPanel:
    """Dua subplot histogram intensitas piksel, bergaya gelap."""

    def __init__(self, parent, ui_scale=1.0):
        self.fig = Figure(figsize=(9, 2.2), dpi=95 * ui_scale, facecolor="#1e1e1e")
        self.ax_before = self.fig.add_subplot(121)
        self.ax_after = self.fig.add_subplot(122)
        self.fig.subplots_adjust(left=0.06, right=0.98, top=0.82, bottom=0.20, wspace=0.18)

        self.graph_canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.graph_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Catatan potong skala diletakkan di margin bawah gambar, bukan di area plot.
        self._clip_note = self.fig.text(0.01, 0.02, "", color="#aaaaaa", fontsize=6.5)

    @staticmethod
    def _shared_ymax(h_before, h_after):
        """Batas Y yang sama untuk kedua panel, dipotong bila ada spike ekstrem."""
        flat = np.concatenate([
            h_before["r"], h_before["g"], h_before["b"],
            h_after["r"], h_after["g"], h_after["b"],
        ]).astype(float)
        ymax = float(flat.max()) if flat.size else 1.0
        nonzero = flat[flat > 0]
        clipped = False
        if nonzero.size:
            batas = float(np.percentile(nonzero, SPIKE_PERCENTILE))
            if batas > 0 and ymax > batas * SPIKE_RATIO:
                ymax = batas
                clipped = True
        return max(ymax, 1.0), clipped

    def update(self, before_image, after_image):
        """Hitung ulang dan gambar histogram kedua citra."""
        if before_image is None or after_image is None:
            return

        h_before = compute_rgb_histograms(before_image)
        h_after = compute_rgb_histograms(after_image)
        ymax, clipped = self._shared_ymax(h_before, h_after)
        self._clip_note.set_text(
            "Skala Y dipotong: bin melebihi batas atas" if clipped else "")

        for ax, hist_data, title in [
            (self.ax_before, h_before, "Histogram Intensitas Piksel - BEFORE"),
            (self.ax_after, h_after, "Histogram Intensitas Piksel - AFTER"),
        ]:
            ax.clear()
            ax.set_facecolor("#252526")
            ax.set_axisbelow(True)
            # Batang per intensitas, bertumpuk seperti referensi. Biru digambar
            # terakhir agar berada di depan.
            for channel, color in [("r", "#ff5555"), ("g", "#50fa7b"), ("b", "#61afef")]:
                ax.bar(range(256), hist_data[channel], width=1.0, align="center",
                       color=color, alpha=0.5, linewidth=0.3, edgecolor="#252526")
            ax.set_title(title, color="#e0e0e0", fontsize=8.5, fontweight="bold", pad=4)
            ax.set_xlim([-0.5, 255.5])
            ax.set_ylim(0, ymax * 1.08)
            ax.tick_params(colors="#aaaaaa", labelsize=7)
            ax.grid(True, linestyle="--", alpha=0.2, color="#888888")
            for spine in ax.spines.values():
                spine.set_color("#444444")

        self.graph_canvas.draw()
