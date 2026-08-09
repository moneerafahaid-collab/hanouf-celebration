"""Image helpers for the celebration app."""

from __future__ import annotations

import base64
import io
import mimetypes
from pathlib import Path
from typing import Optional, Tuple

from PIL import Image


def prepare_display_image(
    image: Image.Image,
    max_size: Tuple[int, int] = (900, 900),
) -> Image.Image:
    """Return an RGB copy of the image, resized to fit within max_size."""
    img = image.convert("RGB")
    img.thumbnail(max_size, Image.Resampling.LANCZOS)
    return img


def image_to_base64(image: Image.Image, fmt: str = "JPEG", quality: int = 92) -> str:
    """Encode a PIL image as a base64 data URL."""
    buffer = io.BytesIO()
    save_kwargs = {"format": fmt}
    if fmt.upper() in {"JPEG", "JPG"}:
        save_kwargs["quality"] = quality
        save_kwargs["optimize"] = True
    image.save(buffer, **save_kwargs)
    encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
    mime = "image/jpeg" if fmt.upper() in {"JPEG", "JPG"} else f"image/{fmt.lower()}"
    return f"data:{mime};base64,{encoded}"


def file_to_data_url(path: Path, max_bytes: int = 4_000_000) -> Optional[str]:
    """Encode a local media file as a data URL when it is within size limits."""
    if not path.is_file():
        return None
    if path.stat().st_size > max_bytes:
        return None
    mime, _ = mimetypes.guess_type(str(path))
    mime = mime or "application/octet-stream"
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"
