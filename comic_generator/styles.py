"""Definitions for supported comic styles."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List


@dataclass(frozen=True)
class ComicStyle:
    """Representation of a supported comic style.

    Attributes:
        key: Internal identifier for the style.
        title: Display name.
        description: Short marketing description shown in the UI.
        palette: A set of hex colors that represent the style's palette.
        prompt_template: Template used to enrich prompts when calling the image API.
        lighting: Text snippet describing how the lighting should look.
        texture: Additional texture keywords for the prompt.
    """

    key: str
    title: str
    description: str
    palette: List[str]
    prompt_template: str
    lighting: str
    texture: str

    def build_prompt(self, subject: str) -> str:
        """Return a fully rendered prompt for the given subject."""
        cleaned_subject = subject.strip() or "enigmatic hero in a dramatic pose"
        palette = ", ".join(self.palette)
        return self.prompt_template.format(
            subject=cleaned_subject,
            palette=palette,
            lighting=self.lighting,
            texture=self.texture,
            style=self.title,
        )

    def palette_css(self) -> str:
        """Return a CSS linear-gradient snippet for the palette."""
        if not self.palette:
            return "linear-gradient(135deg, #111, #444)"
        stops = ", ".join(self.palette)
        return f"linear-gradient(135deg, {stops})"


AVAILABLE_STYLES: List[ComicStyle] = [
    ComicStyle(
        key="neo_tokyo",
        title="霓虹新都",
        description="赛博朋克都市光影，霓虹反射与高能节奏。",
        palette=["#ff71ce", "#01cdfe", "#05ffa1", "#b967ff"],
        prompt_template=(
            "{subject}, stylized as a Japanese cyberpunk manga splash art, {lighting}, "
            "vivid rim lights, electric signage reflections, kinetic perspective, "
            "crisp ink line art, {texture}, color palette of {palette}"
        ),
        lighting="neon glow with high-contrast shadows",
        texture="holographic glitches and rain droplets",
    ),
    ComicStyle(
        key="ink_noir",
        title="墨影侦探",
        description="高对比度的黑白推理风格，光影如电影胶片。",
        palette=["#0f0f0f", "#ffffff", "#bcbcbc", "#3f3f3f"],
        prompt_template=(
            "{subject}, noir detective manga illustration, {lighting}, deep chiaroscuro, "
            "grainy film texture, expressive cross-hatching, {texture}, "+
            "monochrome palette of {palette}"
        ),
        lighting="sharp key lights with long shadows",
        texture="paper grain and analogue noise",
    ),
    ComicStyle(
        key="pastel_dream",
        title="柔彩幻梦",
        description="浪漫梦幻的少女漫，细腻的色彩与闪烁的光晕。",
        palette=["#ffe6f7", "#ffc0d9", "#c5f8f8", "#fff5d7"],
        prompt_template=(
            "{subject}, shoujo manga illustration, {lighting}, sparkling particles, "
            "soft watercolor ink, {texture}, pastel palette of {palette}"
        ),
        lighting="glittering volumetric light and gentle bloom",
        texture="delicate brush strokes and shimmering lace",
    ),
    ComicStyle(
        key="retro_pop",
        title="复古热血",
        description="鲜艳粗犷的黄金年代热血漫画，分镜爆发力十足。",
        palette=["#ffcc00", "#ff5733", "#1e1f26", "#f4f1bb"],
        prompt_template=(
            "{subject}, classic 90s shonen manga poster, {lighting}, halftone dots, "
            "bold screen tones, {texture}, saturated palette of {palette}"
        ),
        lighting="dramatic spotlights with energetic highlights",
        texture="speed lines and ink splashes",
    ),
]


_STYLE_MAP: Dict[str, ComicStyle] = {style.key: style for style in AVAILABLE_STYLES}


def get_style_by_key(key: str) -> ComicStyle:
    """Return a style by its key, raising :class:`KeyError` if missing."""
    return _STYLE_MAP[key]


def iter_styles() -> Iterable[ComicStyle]:
    """Return an iterator over all available styles."""
    return _STYLE_MAP.values()


__all__ = ["ComicStyle", "AVAILABLE_STYLES", "get_style_by_key", "iter_styles"]
