import numpy as np  # noqa: F401
from PIL import Image

from conftest import photo_of_page
from studio import cli


def _save_photo(tmp_path, name="sketch.png"):
    path = tmp_path / name
    Image.fromarray(photo_of_page()).save(path)
    return path


def test_cli_scan_defaults_output_next_to_input(tmp_path, capsys):
    src = _save_photo(tmp_path, "sketch.jpg.png")
    code = cli.main(["scan", str(src)])
    assert code == 0
    assert (tmp_path / "sketch.jpg_lines.png").exists()
    assert "sketch.jpg_lines.png" in capsys.readouterr().out


def test_cli_scan_reports_missing_input_with_nonzero_exit(tmp_path, capsys):
    code = cli.main(["scan", str(tmp_path / "nope.jpg")])
    assert code != 0
    assert "nope.jpg" in capsys.readouterr().err
