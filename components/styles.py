"""Global Streamlit / page styles for the luxury celebration theme."""

from __future__ import annotations

import streamlit as st

GLOBAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&family=Playfair+Display:wght@600;700&display=swap');

:root {
  --gold: #d4af37;
  --gold-light: #f3e5ab;
  --gold-deep: #b8860b;
  --champagne: #f7f0e1;
  --ink: #1a1408;
  --glass: rgba(255, 255, 255, 0.12);
  --glass-border: rgba(212, 175, 55, 0.45);
}

html, body, [data-testid="stAppViewContainer"] {
  background:
    radial-gradient(ellipse at 20% 10%, rgba(212, 175, 55, 0.28), transparent 45%),
    radial-gradient(ellipse at 80% 0%, rgba(255, 215, 128, 0.18), transparent 40%),
    linear-gradient(160deg, #1a1206 0%, #3d2a0f 38%, #6b4e1e 70%, #2a1c0a 100%) !important;
  color: var(--champagne);
  font-family: 'Cairo', sans-serif;
}

[data-testid="stHeader"] {
  background: transparent !important;
}

[data-testid="stToolbar"] { display: none; }

.block-container {
  padding-top: 1.4rem !important;
  padding-bottom: 2rem !important;
  max-width: 1100px !important;
}

h1, h2, h3, p, label, span, div {
  font-family: 'Cairo', sans-serif !important;
}

.luxury-hero {
  text-align: center;
  margin: 0.5rem auto 1.4rem;
  padding: 1.6rem 1.4rem;
  border-radius: 24px;
  background: linear-gradient(135deg, rgba(255,255,255,0.10), rgba(212,175,55,0.08));
  border: 1px solid var(--glass-border);
  box-shadow: 0 20px 60px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.18);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  animation: heroIn 0.9s ease both;
}

.luxury-hero h1 {
  margin: 0;
  font-size: clamp(1.8rem, 4vw, 2.8rem);
  font-weight: 800;
  background: linear-gradient(120deg, #fff6d6, #d4af37 45%, #fff1b8 70%, #b8860b);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
  letter-spacing: 0.02em;
}

.luxury-hero p {
  margin: 0.75rem 0 0;
  color: rgba(247, 240, 225, 0.88);
  font-size: clamp(0.95rem, 2.2vw, 1.15rem);
}

.glass-panel {
  border-radius: 22px;
  background: rgba(255,255,255,0.08);
  border: 1px solid rgba(212,175,55,0.35);
  box-shadow: 0 16px 40px rgba(0,0,0,0.28);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  padding: 1.25rem 1.35rem 1.5rem;
}

div[data-testid="stFileUploader"] {
  background: rgba(255,255,255,0.06);
  border: 1px dashed rgba(212,175,55,0.55);
  border-radius: 18px;
  padding: 0.75rem;
}

div[data-testid="stFileUploader"] section {
  border: none !important;
}

.stButton > button {
  width: 100%;
  border: none !important;
  border-radius: 999px !important;
  padding: 0.85rem 1.4rem !important;
  font-weight: 700 !important;
  font-size: 1.05rem !important;
  color: #1a1206 !important;
  background: linear-gradient(135deg, #f6e27a, #d4af37 45%, #b8860b) !important;
  box-shadow: 0 10px 30px rgba(212,175,55,0.35) !important;
  transition: transform 0.25s ease, box-shadow 0.25s ease !important;
}

.stButton > button:hover {
  transform: translateY(-2px) scale(1.01);
  box-shadow: 0 14px 36px rgba(212,175,55,0.5) !important;
}

@keyframes heroIn {
  from { opacity: 0; transform: translateY(18px); }
  to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 768px) {
  .block-container { padding-left: 0.8rem !important; padding-right: 0.8rem !important; }
  .luxury-hero { padding: 1.2rem 1rem; }
}
</style>
"""


def inject_global_styles() -> None:
    st.markdown(GLOBAL_CSS, unsafe_allow_html=True)
