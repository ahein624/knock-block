from PIL import Image, ImageDraw, ImageFont
from knockblock_shared.scene import Scene, Theme

PALETTES: dict[Theme, tuple[str, str, str]] = {
    Theme.NEUTRAL: ("#080b10", "#f4f7fb", "#7b8798"),
    Theme.INFO: ("#061727", "#38bdf8", "#bae6fd"),
    Theme.SUCCESS: ("#061c13", "#4ade80", "#bbf7d0"),
    Theme.WARNING: ("#231704", "#fbbf24", "#fef3c7"),
    Theme.DANGER: ("#25080c", "#fb4b5d", "#fecdd3"),
}


class SceneRenderer:
    def __init__(self, width: int = 64, height: int = 32) -> None:
        self.width = width
        self.height = height
        self.font = ImageFont.load_default()

    def render(self, scene: Scene) -> Image.Image:
        background, primary, secondary = PALETTES[scene.theme]
        frame = Image.new("RGB", (self.width, self.height), background)
        draw = ImageDraw.Draw(frame)
        draw.rectangle((0, 0, 2, self.height - 1), fill=primary)
        title = self._fit(scene.title.upper(), self.width - 8)
        draw.text((6, 5), title, font=self.font, fill=primary)
        if scene.subtitle:
            subtitle = self._fit(scene.subtitle, self.width - 8)
            draw.text((6, 18), subtitle, font=self.font, fill=secondary)
        return frame

    def _fit(self, text: str, max_width: int) -> str:
        while text and self.font.getlength(text) > max_width:
            text = text[:-1]
        return text
