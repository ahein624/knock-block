from knockblock_renderer.engine import SceneRenderer
from knockblock_shared.scene import Scene


def test_renderer_produces_native_rgb_frame() -> None:
    frame = SceneRenderer(64, 32).render(Scene(title="ON CALL", subtitle="Back at 2 PM"))
    assert frame.size == (64, 32)
    assert frame.mode == "RGB"
