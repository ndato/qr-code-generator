import os
import sys

import pytest
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import main


class TestQRCodeGenerator:
    def test_basic_generation(self, tmp_path):
        output = tmp_path / "test_basic.png"
        sys.argv = ["main.py", "A", "-o", str(output)]
        main()
        assert output.exists()
        img = Image.open(output)
        assert img.size == (290, 290)

    def test_custom_version(self, tmp_path):
        output = tmp_path / "test_version.png"
        sys.argv = ["main.py", "A", "-o", str(output), "--version", "5"]
        main()
        assert output.exists()
        img = Image.open(output)
        assert img.size == (450, 450)

    def test_custom_box_size(self, tmp_path):
        output = tmp_path / "test_box.png"
        sys.argv = ["main.py", "A", "-o", str(output), "--box-size", "20"]
        main()
        assert output.exists()
        img = Image.open(output)
        assert img.size == (580, 580)

    def test_custom_border(self, tmp_path):
        output = tmp_path / "test_border.png"
        sys.argv = ["main.py", "A", "-o", str(output), "--border", "10"]
        main()
        assert output.exists()
        img = Image.open(output)
        assert img.size == (410, 410)

    def test_error_correction_levels(self, tmp_path):
        for level in ["L", "M", "Q", "H"]:
            output = tmp_path / f"test_ec_{level}.png"
            sys.argv = ["main.py", "A", "-o", str(output), "--error-correction", level]
            main()
            assert output.exists()

    def test_custom_colors(self, tmp_path):
        output = tmp_path / "test_colors.png"
        sys.argv = [
            "main.py",
            "A",
            "-o",
            str(output),
            "--fill-color",
            "red",
            "--back-color",
            "blue",
            "--border",
            "2",
        ]
        main()
        assert output.exists()
        img = Image.open(output).convert("RGBA")
        # (20,20) is in QR code area (red module)
        assert img.getpixel((20, 20)) == (255, 0, 0, 255)
        # (240,240) is in background area (blue)
        assert img.getpixel((240, 240)) == (0, 0, 255, 255)

    def test_invalid_version(self, capsys):
        sys.argv = ["main.py", "A", "--version", "50"]
        with pytest.raises(SystemExit):
            main()
        captured = capsys.readouterr()
        assert "invalid choice" in captured.err

    def test_missing_data_argument(self, capsys):
        sys.argv = ["main.py"]
        with pytest.raises(SystemExit):
            main()
        captured = capsys.readouterr()
        assert "required" in captured.err
