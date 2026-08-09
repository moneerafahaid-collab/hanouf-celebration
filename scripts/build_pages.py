"""Build a static index.html for GitHub Pages preview."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from components.celebration import DEFAULT_VIDEO_SOURCES, _build_html


def main() -> None:
    html = _build_html(
        "assets/license_hanouf.png",
        list(DEFAULT_VIDEO_SOURCES),
        "assets/celebration_audio.mp4",
    )
    html = html.replace("background: transparent;", "background: #211508;")
    html = html.replace(
        "height: 900px;\n    max-height: 100vh;\n    border-radius: 28px;",
        "height: 100vh;\n    max-height: 100vh;\n    border-radius: 0;",
    )
    html = html.replace(
        ".stage { height: 820px; border-radius: 20px; }",
        ".stage { height: 100vh; border-radius: 0; }",
    )
    if "<title>" not in html:
        html = html.replace(
            '<meta name="viewport"',
            "<title>مبروك يا هنوف — إصدار الرخصة</title>\n"
            '<meta name="viewport"',
        )
    out = ROOT / "index.html"
    out.write_text(html, encoding="utf-8")
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
