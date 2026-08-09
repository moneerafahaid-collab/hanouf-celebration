"""Interactive celebration scene rendered via HTML/CSS/JS inside Streamlit."""

from __future__ import annotations

import html
import streamlit.components.v1 as components


DEFAULT_VIDEO_SOURCES = (
    "https://videos.pexels.com/video-files/3129671/3129671-hd_1280_720_30fps.mp4",
    "https://videos.pexels.com/video-files/3129671/3129671-sd_640_360_30fps.mp4",
)


def render_celebration(
    image_data_url: str,
    height: int = 920,
    video_data_url: str | None = None,
    audio_data_url: str | None = None,
) -> None:
    """Render the full celebration experience with the uploaded image."""
    safe_src = html.escape(image_data_url, quote=True)
    video_sources = (
        [html.escape(video_data_url, quote=True)]
        if video_data_url
        else list(DEFAULT_VIDEO_SOURCES)
    )
    audio_src = html.escape(audio_data_url, quote=True) if audio_data_url else ""
    components.html(
        _build_html(safe_src, video_sources, audio_src),
        height=height,
        scrolling=False,
    )


def _build_html(
    image_src: str,
    video_sources: list[str] | None = None,
    audio_src: str = "",
) -> str:
    sources = video_sources or list(DEFAULT_VIDEO_SOURCES)
    video_tags = "\n".join(
        f'      <source src="{src}" type="video/mp4" />' for src in sources
    )
    audio_tag = (
        f'    <audio id="celebrateAudio" preload="auto" playsinline>'
        f'<source src="{audio_src}" type="video/mp4" />'
        f'<source src="{audio_src}" type="audio/mp4" /></audio>'
        if audio_src
        else '    <audio id="celebrateAudio" preload="auto"></audio>'
    )
    return f"""
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@500;700;800;900&family=Amiri:wght@700&display=swap" rel="stylesheet" />
<style>
  :root {{
    --gold: #d4af37;
    --gold-soft: #f6e7a5;
    --gold-deep: #9a7209;
    --ink: #1a1206;
    --glass: rgba(255, 255, 255, 0.12);
  }}

  * {{ box-sizing: border-box; margin: 0; padding: 0; }}

  html, body {{
    width: 100%;
    height: 100%;
    overflow: hidden;
    font-family: 'Cairo', sans-serif;
    background: transparent;
    color: #fff8e7;
  }}

  .stage {{
    position: relative;
    width: 100%;
    height: 900px;
    max-height: 100vh;
    border-radius: 28px;
    overflow: hidden;
    border: 1px solid rgba(212, 175, 55, 0.45);
    box-shadow: 0 24px 70px rgba(0,0,0,0.45), inset 0 1px 0 rgba(255,255,255,0.15);
    background:
      radial-gradient(ellipse at 50% 20%, rgba(255, 215, 128, 0.18), transparent 50%),
      linear-gradient(165deg, #211508 0%, #4a3212 45%, #2b1b09 100%);
  }}

  .bg-video {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    object-fit: cover;
    opacity: 0.28;
    pointer-events: none;
    filter: saturate(1.15) contrast(1.05);
  }}

  .vignette {{
    position: absolute;
    inset: 0;
    background:
      radial-gradient(ellipse at center, transparent 35%, rgba(10,6,2,0.55) 100%),
      linear-gradient(180deg, rgba(0,0,0,0.15), transparent 30%, rgba(0,0,0,0.35));
    pointer-events: none;
    z-index: 1;
  }}

  canvas#fx {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    z-index: 2;
    pointer-events: none;
  }}

  .side-react {{
    position: absolute;
    top: 50%;
    transform: translateY(-50%);
    z-index: 4;
    display: flex;
    flex-direction: column;
    gap: 14px;
    align-items: center;
    pointer-events: none;
  }}

  .side-react.left {{ left: 10px; }}
  .side-react.right {{ right: 10px; }}

  .react-item {{
    width: clamp(52px, 9vw, 88px);
    height: clamp(52px, 9vw, 88px);
    border-radius: 22px;
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(212,175,55,0.35);
    backdrop-filter: blur(10px);
    display: grid;
    place-items: center;
    font-size: clamp(1.6rem, 3.5vw, 2.4rem);
    animation: bounceDance 1.4s ease-in-out infinite;
    box-shadow: 0 10px 24px rgba(0,0,0,0.25);
  }}

  .react-item:nth-child(2) {{ animation-delay: 0.18s; }}
  .react-item:nth-child(3) {{ animation-delay: 0.36s; }}
  .react-item img {{
    width: 78%;
    height: 78%;
    object-fit: contain;
    border-radius: 12px;
  }}

  .balloons {{
    position: absolute;
    inset: 0;
    z-index: 3;
    pointer-events: none;
    overflow: hidden;
  }}

  .balloon {{
    position: absolute;
    bottom: -120px;
    width: 34px;
    height: 44px;
    border-radius: 50% 50% 45% 45%;
    animation: floatUp linear infinite;
    opacity: 0.85;
  }}

  .balloon::after {{
    content: '';
    position: absolute;
    left: 50%;
    top: 100%;
    width: 1px;
    height: 46px;
    background: rgba(255,255,255,0.45);
    transform: translateX(-50%);
  }}

  .content {{
    position: relative;
    z-index: 5;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 18px 16px 28px;
    text-align: center;
  }}

  .title-wrap {{
    margin-bottom: 18px;
    opacity: 0;
    transform: translateY(-12px);
    transition: opacity 0.8s ease, transform 0.8s ease;
  }}

  .title-wrap.show {{
    opacity: 1;
    transform: translateY(0);
  }}

  .congrats {{
    font-family: 'Amiri', 'Cairo', serif;
    font-size: clamp(1.7rem, 5.2vw, 3.1rem);
    font-weight: 700;
    line-height: 1.35;
    background: linear-gradient(120deg, #fff8d6, #f0d56a 35%, #fff 50%, #d4af37 70%, #f7e7a2);
    background-size: 220% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: shimmerText 3.2s linear infinite, arabicPulse 2.4s ease-in-out infinite;
    text-shadow: 0 0 30px rgba(212,175,55,0.25);
    letter-spacing: 0.01em;
  }}

  .subtitle {{
    margin-top: 8px;
    color: rgba(255,248,231,0.82);
    font-size: clamp(0.9rem, 2.2vw, 1.1rem);
  }}

  .hint {{
    margin-top: 10px;
    font-size: 0.92rem;
    color: rgba(246, 231, 165, 0.9);
    animation: pulseHint 1.6s ease-in-out infinite;
  }}

  .hint.hide {{ opacity: 0; animation: none; }}

  .envelope-scene {{
    position: relative;
    width: min(320px, 72vw);
    height: min(230px, 52vw);
    cursor: pointer;
    transform-style: preserve-3d;
    perspective: 1000px;
    transition: transform 0.35s ease;
    margin-top: 8px;
  }}

  .envelope-scene:hover {{ transform: scale(1.03); }}
  .envelope-scene.opened {{ cursor: default; }}

  .envelope {{
    position: relative;
    width: 100%;
    height: 100%;
    transform-style: preserve-3d;
  }}

  .env-body {{
    position: absolute;
    inset: 0;
    border-radius: 10px 10px 16px 16px;
    background:
      linear-gradient(160deg, #f4e3a1 0%, #d4af37 42%, #b1892a 100%);
    box-shadow:
      0 22px 40px rgba(0,0,0,0.4),
      inset 0 1px 0 rgba(255,255,255,0.45),
      inset 0 -8px 18px rgba(0,0,0,0.12);
    overflow: hidden;
  }}

  .env-body::before {{
    content: '';
    position: absolute;
    inset: 10px;
    border: 1px solid rgba(255,255,255,0.28);
    border-radius: 8px 8px 12px 12px;
    pointer-events: none;
  }}

  .env-flap {{
    position: absolute;
    left: 0;
    top: 0;
    width: 100%;
    height: 58%;
    transform-origin: top center;
    transform: rotateX(0deg);
    transition: transform 0.85s cubic-bezier(0.22, 1, 0.36, 1);
    z-index: 4;
    clip-path: polygon(0 0, 100% 0, 50% 100%);
    background: linear-gradient(180deg, #ffe9a8 0%, #d4af37 70%, #a97c12 100%);
    filter: drop-shadow(0 8px 10px rgba(0,0,0,0.22));
  }}

  .envelope-scene.opened .env-flap {{
    transform: rotateX(180deg);
    z-index: 1;
  }}

  .env-pocket {{
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 72%;
    z-index: 3;
    background:
      linear-gradient(180deg, transparent 0%, rgba(0,0,0,0.08) 18%, transparent 40%),
      linear-gradient(135deg, transparent 48%, rgba(255,255,255,0.18) 50%, transparent 52%),
      linear-gradient(160deg, #efd789, #c9a227 55%, #8f6b12);
    clip-path: polygon(0 28%, 50% 0, 100% 28%, 100% 100%, 0 100%);
    box-shadow: inset 0 12px 20px rgba(0,0,0,0.12);
  }}

  .seal {{
    position: absolute;
    left: 50%;
    top: 42%;
    width: 46px;
    height: 46px;
    transform: translate(-50%, -50%);
    border-radius: 50%;
    z-index: 5;
    background: radial-gradient(circle at 35% 30%, #ffd978, #b8860b 60%, #7a5608);
    box-shadow: 0 6px 14px rgba(0,0,0,0.35), inset 0 1px 0 rgba(255,255,255,0.4);
    display: grid;
    place-items: center;
    color: #fff8e7;
    font-size: 1.1rem;
    transition: opacity 0.4s ease, transform 0.4s ease;
  }}

  .envelope-scene.opened .seal {{
    opacity: 0;
    transform: translate(-50%, -50%) scale(0.4);
  }}

  .photo-card {{
    position: absolute;
    left: 50%;
    bottom: 28%;
    width: min(240px, 62vw);
    aspect-ratio: 3 / 4;
    transform: translate(-50%, 20%) scale(0.35);
    opacity: 0;
    z-index: 2;
    border-radius: 16px;
    overflow: hidden;
    border: 3px solid rgba(246, 231, 165, 0.95);
    box-shadow: 0 18px 40px rgba(0,0,0,0.45), 0 0 0 1px rgba(212,175,55,0.4);
    background: #111;
    transition:
      transform 1.1s cubic-bezier(0.22, 1, 0.36, 1),
      opacity 0.7s ease,
      bottom 1.1s cubic-bezier(0.22, 1, 0.36, 1);
  }}

  .photo-card.show {{
    opacity: 1;
    bottom: 105%;
    transform: translate(-50%, 0) scale(1);
  }}

  .photo-card img {{
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
  }}

  .sparkle-ring {{
    position: absolute;
    inset: -18px;
    pointer-events: none;
    opacity: 0;
    transition: opacity 0.5s ease;
  }}

  .photo-card.show .sparkle-ring {{
    opacity: 1;
    animation: sparkleSpin 8s linear infinite;
  }}

  .sparkle-ring span {{
    position: absolute;
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: radial-gradient(circle, #fff 0%, #f6e7a5 40%, transparent 70%);
    box-shadow: 0 0 10px #ffd978;
  }}

  .glass-badge {{
    margin-top: 22px;
    padding: 10px 18px;
    border-radius: 999px;
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(212,175,55,0.4);
    backdrop-filter: blur(12px);
    font-size: 0.9rem;
    color: #fff4cf;
    opacity: 0;
    transform: translateY(10px);
    transition: opacity 0.6s ease 0.5s, transform 0.6s ease 0.5s;
  }}

  .glass-badge.show {{
    opacity: 1;
    transform: translateY(0);
  }}

  .sound-btn {{
    position: absolute;
    top: 14px;
    left: 14px;
    z-index: 8;
    border: 1px solid rgba(212,175,55,0.45);
    background: rgba(255,255,255,0.12);
    color: #fff6d8;
    border-radius: 999px;
    padding: 8px 14px;
    font-family: 'Cairo', sans-serif;
    font-size: 0.85rem;
    cursor: pointer;
    backdrop-filter: blur(10px);
  }}

  @keyframes bounceDance {{
    0%, 100% {{ transform: translateY(0) rotate(-4deg) scale(1); }}
    50% {{ transform: translateY(-12px) rotate(4deg) scale(1.06); }}
  }}

  @keyframes floatUp {{
    0% {{ transform: translateY(0) translateX(0) rotate(0deg); opacity: 0; }}
    10% {{ opacity: 0.9; }}
    100% {{ transform: translateY(-110vh) translateX(30px) rotate(18deg); opacity: 0; }}
  }}

  @keyframes shimmerText {{
    0% {{ background-position: 0% center; }}
    100% {{ background-position: 220% center; }}
  }}

  @keyframes arabicPulse {{
    0%, 100% {{ transform: scale(1); filter: drop-shadow(0 0 0 rgba(212,175,55,0)); }}
    50% {{ transform: scale(1.03); filter: drop-shadow(0 0 18px rgba(212,175,55,0.45)); }}
  }}

  @keyframes pulseHint {{
    0%, 100% {{ opacity: 0.55; }}
    50% {{ opacity: 1; }}
  }}

  @keyframes sparkleSpin {{
    from {{ transform: rotate(0deg); }}
    to {{ transform: rotate(360deg); }}
  }}

  @media (max-width: 700px) {{
    .stage {{ height: 820px; border-radius: 20px; }}
    .side-react.left {{ left: 4px; }}
    .side-react.right {{ right: 4px; }}
    .react-item {{ border-radius: 16px; }}
    .envelope-scene {{ margin-top: 28px; }}
    .photo-card.show {{ bottom: 95%; }}
  }}
</style>
</head>
<body>
  <div class="stage" id="stage">
    <video class="bg-video" id="bgVideo" autoplay muted loop playsinline playsInline webkit-playsinline>
{video_tags}
    </video>
{audio_tag}
    <div class="vignette"></div>
    <canvas id="fx"></canvas>
    <div class="balloons" id="balloons"></div>

    <button class="sound-btn" id="soundBtn" type="button">🔊 تشغيل الصوت</button>

    <div class="side-react left" aria-hidden="true">
      <div class="react-item">🥳</div>
      <div class="react-item">
        <img src="https://media.giphy.com/media/l0MYt5jPR6QX5pnqM/giphy.gif" alt="dance" />
      </div>
      <div class="react-item">💃</div>
    </div>
    <div class="side-react right" aria-hidden="true">
      <div class="react-item">🎉</div>
      <div class="react-item">
        <img src="https://media.giphy.com/media/5GoVLqeAOo6PK/giphy.gif" alt="happy" />
      </div>
      <div class="react-item">✨</div>
    </div>

    <div class="content">
      <div class="title-wrap" id="titleWrap">
        <h1 class="congrats">مبروك إصدار الرخصة</h1>
        <p class="subtitle">يا هنوف ياأقوى حكم فيك يالسعودية</p>
        <p class="hint" id="hint">اضغطي على الظرف لفتح الرخصة ✉️</p>
      </div>

      <div class="envelope-scene" id="envelope" role="button" tabindex="0" aria-label="فتح الظرف">
        <div class="photo-card" id="photoCard">
          <div class="sparkle-ring" id="sparkleRing"></div>
          <img src="{image_src}" alt="الصورة المرفوعة" />
        </div>
        <div class="envelope">
          <div class="env-body"></div>
          <div class="env-flap"></div>
          <div class="env-pocket"></div>
          <div class="seal">♛</div>
        </div>
      </div>

      <div class="glass-badge" id="badge">استمري يابطله</div>
    </div>
  </div>

<script>
(function () {{
  const envelope = document.getElementById('envelope');
  const photoCard = document.getElementById('photoCard');
  const titleWrap = document.getElementById('titleWrap');
  const hint = document.getElementById('hint');
  const badge = document.getElementById('badge');
  const canvas = document.getElementById('fx');
  const ctx = canvas.getContext('2d');
  const soundBtn = document.getElementById('soundBtn');
  const bgVideo = document.getElementById('bgVideo');
  const celebrateAudio = document.getElementById('celebrateAudio');
  const balloonsEl = document.getElementById('balloons');
  const sparkleRing = document.getElementById('sparkleRing');
  const stage = document.getElementById('stage');

  let opened = false;
  let audioCtx = null;
  let soundEnabled = false;
  let celebrateHard = false;
  let audioStarted = false;

  function startCelebrateAudio() {{
    if (!celebrateAudio || !celebrateAudio.querySelector('source[src]')) return;
    celebrateAudio.muted = false;
    const playPromise = celebrateAudio.play();
    if (playPromise && playPromise.then) {{
      playPromise.then(() => {{
        audioStarted = true;
        soundEnabled = true;
        soundBtn.textContent = '🔇 كتم الصوت';
      }}).catch(() => {{}});
    }}
  }}

  function stopCelebrateAudio() {{
    if (!celebrateAudio) return;
    celebrateAudio.pause();
    celebrateAudio.muted = true;
  }}

  function resize() {{
    const rect = canvas.parentElement.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.floor(rect.width * dpr);
    canvas.height = Math.floor(rect.height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }}
  resize();
  window.addEventListener('resize', resize);

  // Balloons
  const balloonColors = ['#f6e7a5', '#d4af37', '#ff8fab', '#7ec8ff', '#c9f24b', '#ffd166'];
  for (let i = 0; i < 14; i++) {{
    const b = document.createElement('div');
    b.className = 'balloon';
    b.style.left = Math.random() * 100 + '%';
    b.style.background = balloonColors[i % balloonColors.length];
    b.style.animationDuration = (10 + Math.random() * 10) + 's';
    b.style.animationDelay = (-Math.random() * 12) + 's';
    b.style.width = (26 + Math.random() * 18) + 'px';
    b.style.height = (36 + Math.random() * 20) + 'px';
    balloonsEl.appendChild(b);
  }}

  // Sparkles around photo
  for (let i = 0; i < 12; i++) {{
    const s = document.createElement('span');
    const angle = (i / 12) * Math.PI * 2;
    const r = 48 + (i % 3) * 10;
    s.style.left = 50 + Math.cos(angle) * r + '%';
    s.style.top = 50 + Math.sin(angle) * r + '%';
    sparkleRing.appendChild(s);
  }}

  // Particles / confetti / fireworks
  const confetti = [];
  const sparks = [];
  const rockets = [];

  function spawnConfetti(burst = 40, x = null, y = null) {{
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    for (let i = 0; i < burst; i++) {{
      confetti.push({{
        x: x ?? Math.random() * w,
        y: y ?? -20 - Math.random() * 40,
        w: 4 + Math.random() * 6,
        h: 6 + Math.random() * 10,
        vx: -2 + Math.random() * 4,
        vy: 1.5 + Math.random() * 3.5,
        rot: Math.random() * Math.PI,
        vr: -0.15 + Math.random() * 0.3,
        color: ['#d4af37', '#fff1b0', '#ff6b6b', '#4ecdc4', '#ffe66d', '#f7fff7'][Math.floor(Math.random()*6)],
        life: 1
      }});
    }}
  }}

  function spawnGoldenBurst(x, y, n = 60) {{
    for (let i = 0; i < n; i++) {{
      const a = Math.random() * Math.PI * 2;
      const sp = 2 + Math.random() * 6;
      sparks.push({{
        x, y,
        vx: Math.cos(a) * sp,
        vy: Math.sin(a) * sp - 1,
        life: 1,
        size: 1.5 + Math.random() * 3,
        color: Math.random() > 0.35 ? '#ffd978' : '#fff'
      }});
    }}
  }}

  function launchRocket() {{
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    rockets.push({{
      x: Math.random() * w * 0.8 + w * 0.1,
      y: h,
      vy: -(7 + Math.random() * 4),
      color: ['#ffd978', '#ff6b9d', '#7afcff', '#b8ff66'][Math.floor(Math.random()*4)],
      exploded: false
    }});
  }}

  function explodeRocket(r) {{
    for (let i = 0; i < 48; i++) {{
      const a = (i / 48) * Math.PI * 2 + Math.random() * 0.2;
      const sp = 1.5 + Math.random() * 4.5;
      sparks.push({{
        x: r.x, y: r.y,
        vx: Math.cos(a) * sp,
        vy: Math.sin(a) * sp,
        life: 1,
        size: 1.8 + Math.random() * 2.2,
        color: r.color
      }});
    }}
  }}

  function ensureAudio() {{
    if (!audioCtx) {{
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC) audioCtx = new AC();
    }}
    if (audioCtx && audioCtx.state === 'suspended') audioCtx.resume();
  }}

  function tone(freq, start, dur, type='sine', gain=0.08) {{
    if (!audioCtx || !soundEnabled) return;
    const o = audioCtx.createOscillator();
    const g = audioCtx.createGain();
    o.type = type;
    o.frequency.setValueAtTime(freq, audioCtx.currentTime + start);
    g.gain.setValueAtTime(0.0001, audioCtx.currentTime + start);
    g.gain.exponentialRampToValueAtTime(gain, audioCtx.currentTime + start + 0.02);
    g.gain.exponentialRampToValueAtTime(0.0001, audioCtx.currentTime + start + dur);
    o.connect(g); g.connect(audioCtx.destination);
    o.start(audioCtx.currentTime + start);
    o.stop(audioCtx.currentTime + start + dur + 0.02);
  }}

  function playFanfare() {{
    ensureAudio();
    // short celebratory arpeggio
    const notes = [523.25, 659.25, 783.99, 1046.5, 783.99, 1046.5];
    notes.forEach((n, i) => tone(n, i * 0.12, 0.28, i % 2 ? 'triangle' : 'sine', 0.07));
    tone(1318.5, 0.75, 0.5, 'triangle', 0.05);
  }}

  function playPop() {{
    ensureAudio();
    tone(180, 0, 0.08, 'square', 0.04);
    tone(420, 0.04, 0.12, 'triangle', 0.05);
  }}

  soundBtn.addEventListener('click', (e) => {{
    e.stopPropagation();
    ensureAudio();
    soundEnabled = !soundEnabled;
    soundBtn.textContent = soundEnabled ? '🔇 كتم الصوت' : '🔊 تشغيل الصوت';
    if (soundEnabled) {{
      if (celebrateAudio && celebrateAudio.querySelector('source[src]')) {{
        if (celebrateAudio.paused || celebrateAudio.ended) {{
          celebrateAudio.currentTime = 0;
        }}
        startCelebrateAudio();
      }} else {{
        playFanfare();
        bgVideo.muted = false;
        bgVideo.play().catch(() => {{}});
      }}
    }} else {{
      stopCelebrateAudio();
      bgVideo.muted = true;
    }}
  }});

  // Autoplay muted background video; start celebration audio as soon as possible
  bgVideo.play().catch(() => {{}});
  startCelebrateAudio();
  // Browsers may block autoplay until a gesture — unlock on first tap
  function unlockAudioOnce() {{
    startCelebrateAudio();
    stage.removeEventListener('pointerdown', unlockAudioOnce);
  }}
  stage.addEventListener('pointerdown', unlockAudioOnce);

  function openEnvelope() {{
    if (opened) return;
    opened = true;
    envelope.classList.add('opened');
    hint.classList.add('hide');
    badge.classList.add('show');
    titleWrap.classList.add('show');
    startCelebrateAudio();

    playPop();
    if (!celebrateAudio || !celebrateAudio.querySelector('source[src]')) {{
      setTimeout(playFanfare, 180);
    }}

    const rect = envelope.getBoundingClientRect();
    const stageRect = canvas.parentElement.getBoundingClientRect();
    const cx = rect.left - stageRect.left + rect.width / 2;
    const cy = rect.top - stageRect.top + rect.height * 0.35;

    spawnGoldenBurst(cx, cy, 90);
    spawnConfetti(80, cx, cy - 20);
    for (let i = 0; i < 3; i++) setTimeout(launchRocket, i * 220);

    setTimeout(() => {{
      photoCard.classList.add('show');
      spawnGoldenBurst(cx, cy - 80, 50);
      celebrateHard = true;
    }}, 420);

    // continuous celebration
    setInterval(() => {{
      if (!celebrateHard) return;
      spawnConfetti(10);
      if (Math.random() > 0.45) launchRocket();
    }}, 900);
  }}

  envelope.addEventListener('click', openEnvelope);
  envelope.addEventListener('keydown', (e) => {{
    if (e.key === 'Enter' || e.key === ' ') {{
      e.preventDefault();
      openEnvelope();
    }}
  }});

  // Gentle ambient confetti before open
  setInterval(() => spawnConfetti(4), 700);
  titleWrap.classList.add('show');

  function frame() {{
    const w = canvas.clientWidth;
    const h = canvas.clientHeight;
    ctx.clearRect(0, 0, w, h);

    // confetti
    for (let i = confetti.length - 1; i >= 0; i--) {{
      const p = confetti[i];
      p.x += p.vx;
      p.y += p.vy;
      p.vy += 0.035;
      p.rot += p.vr;
      p.life -= 0.0035;
      ctx.save();
      ctx.translate(p.x, p.y);
      ctx.rotate(p.rot);
      ctx.globalAlpha = Math.max(p.life, 0);
      ctx.fillStyle = p.color;
      ctx.fillRect(-p.w/2, -p.h/2, p.w, p.h);
      ctx.restore();
      if (p.y > h + 40 || p.life <= 0) confetti.splice(i, 1);
    }}

    // rockets
    for (let i = rockets.length - 1; i >= 0; i--) {{
      const r = rockets[i];
      r.y += r.vy;
      r.vy += 0.06;
      ctx.beginPath();
      ctx.fillStyle = r.color;
      ctx.shadowBlur = 12;
      ctx.shadowColor = r.color;
      ctx.arc(r.x, r.y, 2.5, 0, Math.PI * 2);
      ctx.fill();
      ctx.shadowBlur = 0;
      if (!r.exploded && r.vy >= -1.2) {{
        r.exploded = true;
        explodeRocket(r);
        rockets.splice(i, 1);
      }}
    }}

    // sparks / golden particles
    for (let i = sparks.length - 1; i >= 0; i--) {{
      const s = sparks[i];
      s.x += s.vx;
      s.y += s.vy;
      s.vy += 0.04;
      s.vx *= 0.99;
      s.life -= 0.016;
      ctx.beginPath();
      ctx.globalAlpha = Math.max(s.life, 0);
      ctx.fillStyle = s.color;
      ctx.shadowBlur = 8;
      ctx.shadowColor = s.color;
      ctx.arc(s.x, s.y, s.size, 0, Math.PI * 2);
      ctx.fill();
      ctx.shadowBlur = 0;
      ctx.globalAlpha = 1;
      if (s.life <= 0) sparks.splice(i, 1);
    }}

    requestAnimationFrame(frame);
  }}
  requestAnimationFrame(frame);

  // Soft ambient rockets
  setInterval(() => {{
    if (Math.random() > 0.55) launchRocket();
  }}, 1600);
}})();
</script>
</body>
</html>
"""
