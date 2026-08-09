"""Luxury license celebration app — Streamlit entry point."""

from __future__ import annotations

from pathlib import Path

from PIL import Image
import streamlit as st

from components import inject_global_styles, render_celebration
from utils import file_to_data_url, image_to_base64, prepare_display_image

ROOT = Path(__file__).resolve().parent
LOCAL_VIDEO = ROOT / "assets" / "celebration.mp4"
LOCAL_AUDIO = ROOT / "assets" / "celebration_audio.mp4"
LICENSE_IMAGE = ROOT / "assets" / "license_hanouf.png"


st.set_page_config(
    page_title="مبروك إصدار الرخصة — الهنوف",
    page_icon="🎉",
    layout="centered",
    initial_sidebar_state="collapsed",
)


def load_default_license_b64() -> str | None:
    """Load الهنوف's license image baked into the project."""
    if not LICENSE_IMAGE.is_file():
        return None
    image = Image.open(LICENSE_IMAGE)
    display = prepare_display_image(image, max_size=(1000, 1400))
    return image_to_base64(display, fmt="PNG")


def init_state() -> None:
    defaults = {
        "celebrating": False,
        "image_b64": None,
        "image_name": "رخصة الهنوف",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def start_celebration(image_b64: str, image_name: str) -> None:
    st.session_state.image_b64 = image_b64
    st.session_state.image_name = image_name
    st.session_state.celebrating = True
    st.rerun()


def render_landing() -> None:
    st.markdown(
        """
        <div class="luxury-hero">
          <h1>مبروك يا هنوف ✨</h1>
          <p>جاء خبر إصدار الرخصة — افتحي الظرف الذهبي وشوفي المفاجأة</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)

    default_b64 = load_default_license_b64()

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        start = st.button("افتحي الاحتفالية 🎉", use_container_width=True, type="primary")

    if start:
        if default_b64:
            start_celebration(default_b64, "رخصة الهنوف")
        else:
            st.error("أضيفي ملف assets/license_hanouf.png ثم أعيدي المحاولة.")

    st.markdown("</div>", unsafe_allow_html=True)


def render_party() -> None:
    top_l, top_c, top_r = st.columns([1, 2, 1])
    with top_c:
        if st.button("↻ العودة للبداية", use_container_width=True):
            st.session_state.celebrating = False
            st.rerun()

    if not st.session_state.image_b64:
        # Fallback to baked-in license if state was lost
        default_b64 = load_default_license_b64()
        if default_b64:
            st.session_state.image_b64 = default_b64
        else:
            st.session_state.celebrating = False
            st.rerun()
            return

    local_video = file_to_data_url(LOCAL_VIDEO)
    local_audio = file_to_data_url(LOCAL_AUDIO)
    render_celebration(
        st.session_state.image_b64,
        height=940,
        video_data_url=local_video,
        audio_data_url=local_audio,
    )


def main() -> None:
    init_state()
    inject_global_styles()

    if st.session_state.celebrating and st.session_state.image_b64:
        render_party()
    else:
        render_landing()


if __name__ == "__main__":
    main()
