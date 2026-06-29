from pathlib import Path

from PIL.Image import Image

from .base import DisplayDriver


class EmulatorDriver(DisplayDriver):
    def __init__(self, width: int = 64, height: int = 32, output: Path | None = None) -> None:
        self.width = width
        self.height = height
        self.output = output or Path("runtime/previews/current.png")

    def show(self, frame: Image) -> None:
        self.output.parent.mkdir(parents=True, exist_ok=True)
        frame.save(self.output, format="PNG")
