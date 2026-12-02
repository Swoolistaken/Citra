"""Tes lokasi proyek yang dipakai dialog dan media bawaan."""
from app.window import PROJECT_ROOT


def test_project_root_berisi_media_bawaan():
    assert (PROJECT_ROOT / "main.py").is_file()
    assert (PROJECT_ROOT / "sample_image.jpg").is_file()


def test_project_root_berupa_folder_absolut():
    assert PROJECT_ROOT.is_absolute()
    assert PROJECT_ROOT.is_dir()
