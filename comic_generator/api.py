"""API clients for generating comic imagery."""
from __future__ import annotations

import base64
import html
import os
from dataclasses import dataclass
from typing import TYPE_CHECKING, List, Optional, Sequence

from .styles import ComicStyle

if TYPE_CHECKING:  # pragma: no cover - type checking helper
    import requests


@dataclass
class GeneratedImage:
    """Metadata returned by the image API."""

    prompt: str
    image_url: str
    alt_text: Optional[str] = None


class APIError(RuntimeError):
    """Raised when the image API request fails."""


class ImageAPIClient:
    """Client used to communicate with a remote image generation service."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: Optional[str] = None,
        model: str = "gpt-image-1",
        timeout: int = 60,
        session: Optional["requests.Session"] = None,
    ) -> None:
        import requests

        self.api_key = api_key
        self.base_url = base_url.rstrip("/") if base_url else "https://api.openai.com/v1/images"
        self.model = model
        self.timeout = timeout
        self._session = session or requests.Session()

    @property
    def session(self) -> "requests.Session":
        return self._session

    def generate_comic_cards(
        self,
        *,
        style: ComicStyle,
        description: str,
        count: int = 4,
        size: str = "512x512",
    ) -> List[GeneratedImage]:
        """Call the remote API and return generated images."""
        import requests

        prompt = style.build_prompt(description)
        payload = {
            "model": self.model,
            "prompt": prompt,
            "n": count,
            "size": size,
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
        }
        response = self.session.post(
            f"{self.base_url}/generations",
            json=payload,
            timeout=self.timeout,
            headers=headers,
        )
        if response.status_code >= 400:
            raise APIError(f"Image API error {response.status_code}: {response.text}")

        data = response.json()
        images: List[GeneratedImage] = []
        for item in data.get("data", []):
            if "url" in item:
                image_url = item["url"]
            elif "b64_json" in item:
                image_url = f"data:image/png;base64,{item['b64_json']}"
            else:
                continue
            images.append(GeneratedImage(prompt=prompt, image_url=image_url, alt_text=description))
        if not images:
            raise APIError("No images returned from the API")
        return images


class MockImageAPIClient:
    """Offline client that fabricates stylised SVG placeholders.

    Useful for local development or demonstrations when an API key is not
    available. Generates base64-encoded SVG images that can be displayed directly
    in the Streamlit UI without additional dependencies.
    """

    def __init__(self, *, image_size: int = 512) -> None:
        self.image_size = image_size

    def _render_image(self, text_lines: Sequence[str], palette: Sequence[str]) -> str:
        size = self.image_size
        palette = list(palette) or ["#2d2d2d", "#4f4f4f", "#d9d9d9"]
        accent = palette[1 % len(palette)]
        text_color = palette[2 % len(palette)]
        stops: List[str] = []
        total = max(len(palette) - 1, 1)
        for index, color in enumerate(palette):
            offset = int((index / total) * 100)
            stops.append(f"<stop offset='{offset}%' stop-color='{color}' />")
        lines_svg = []
        baseline = 120
        for line in text_lines:
            safe_text = html.escape(line)
            lines_svg.append(
                f"<text x='40' y='{baseline}' fill='{text_color}' font-size='28' font-family='\"Noto Sans CJK\", sans-serif'>{safe_text}</text>"
            )
            baseline += 48
        svg = (
            f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}' viewBox='0 0 {size} {size}'>"
            f"<defs><linearGradient id='bgGrad' x1='0%' y1='0%' x2='100%' y2='100%'>{''.join(stops)}</linearGradient></defs>"
            f"<rect width='100%' height='100%' rx='32' fill='url(#bgGrad)'/>"
            f"<rect x='0' y='0' width='{size}' height='112' fill='{accent}' opacity='0.5'/>"
            f"<rect x='0' y='{size - 96}' width='{size}' height='96' fill='{accent}' opacity='0.35'/>"
            + "".join(lines_svg)
            + "</svg>"
        )
        return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("utf-8")

    def generate_comic_cards(
        self,
        *,
        style: ComicStyle,
        description: str,
        count: int = 4,
        size: str = "512x512",
    ) -> List[GeneratedImage]:
        prompt = style.build_prompt(description)
        palette = style.palette or ["#2d2d2d", "#4f4f4f", "#d9d9d9"]
        cards: List[GeneratedImage] = []
        lines = [style.title, description.strip() or "未设定场景", "Mock Preview"]
        for idx in range(count):
            image_url = self._render_image(lines + [f"Card {idx + 1}"], palette)
            cards.append(GeneratedImage(prompt=prompt, image_url=image_url, alt_text=description))
        return cards


def create_default_client() -> ImageAPIClient | MockImageAPIClient:
    """Create an API client based on environment configuration."""
    api_key = os.getenv("IMAGE_API_KEY")
    if not api_key:
        return MockImageAPIClient()
    base_url = os.getenv("IMAGE_API_BASE_URL")
    model = os.getenv("IMAGE_API_MODEL", "gpt-image-1")
    timeout = int(os.getenv("IMAGE_API_TIMEOUT", "60"))
    return ImageAPIClient(api_key, base_url=base_url, model=model, timeout=timeout)


__all__ = [
    "GeneratedImage",
    "APIError",
    "ImageAPIClient",
    "MockImageAPIClient",
    "create_default_client",
]
