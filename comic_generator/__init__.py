"""Comic generator application package."""

from .api import (
    APIError,
    GeneratedImage,
    ImageAPIClient,
    MockImageAPIClient,
    create_default_client,
)
from .styles import ComicStyle, AVAILABLE_STYLES, get_style_by_key

__all__ = [
    "ImageAPIClient",
    "MockImageAPIClient",
    "GeneratedImage",
    "APIError",
    "ComicStyle",
    "AVAILABLE_STYLES",
    "get_style_by_key",
    "create_default_client",
]
