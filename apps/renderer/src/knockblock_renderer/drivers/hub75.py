from typing import Any

from PIL.Image import Image

from .base import DisplayDriver


class Hub75Driver(DisplayDriver):
    """Lazy hardware adapter so development hosts never require Raspberry Pi bindings."""

    def __init__(self, width: int = 64, height: int = 32, **options: Any) -> None:
        try:
            from rgbmatrix import RGBMatrix, RGBMatrixOptions
        except ImportError as error:
            raise RuntimeError("rpi-rgb-led-matrix bindings are not installed") from error
        matrix_options = RGBMatrixOptions()
        matrix_options.rows = height
        matrix_options.cols = width
        matrix_options.hardware_mapping = options.get("hardware_mapping", "adafruit-hat-pwm")
        self._matrix = RGBMatrix(options=matrix_options)
        self.width = width
        self.height = height

    def show(self, frame: Image) -> None:
        self._matrix.SetImage(frame.convert("RGB"))
