from abc import ABC, abstractmethod

from PIL.Image import Image


class DisplayDriver(ABC):
    width: int
    height: int

    @abstractmethod
    def show(self, frame: Image) -> None:
        """Present an RGB frame on the target display."""
