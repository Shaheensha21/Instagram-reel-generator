import streamlit as st
from pathlib import Path
import uuid
import textwrap
import os

from ai_content_generator import generate_reel_content
from video_engine.video_fetcher import VideoFetcher
from video_engine.video_merger import VideoMerger
from audio_utils import generate_voiceover
from subtitle_engine.srt_generator import generate_srt
from final_composer import compose_final_reel


# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="Instagram Reels Generator",
    page_icon="🎬",
    layout="wide"
)

# =========================
# SESSION STATE
# =========================
for key in ["generated", "content", "final_video_path", "final_video_bytes"]:
    if key not in st.session_state:
        st.session_state[key] = None

# =========================
# PATHS
# =========================
BASE_DIR = Path(__file__).parent
ASSETS_DIR = BASE_DIR / "assets" / "videos"
OUTPUT_DIR = BASE_DIR / "output"

ASSETS_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# =========================
# CLEAN OLD CLIPS
# =========================
def clean_assets():
    for f in ASSETS_DIR.glob("clip_*.mp4"):
        f.unlink()

# =========================
# STYLES
# =========================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #f8cdda, #f5a9c7);
}
.main-title {
    font-size: 44px;
    font-weight: 800;
    color: #0a1f44;
}
.subtitle {
    font-size: 18px;
    color: #1e3a8a;
}
.stButton > button {
    background: linear-gradient(135deg, #0a1f44, #1e3a8a);
    color: white !important;
    font-size: 18px !important;
    padding: 12px 28px !important;
    border-radius: 14px !important;
}
</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================
st.markdown("""
<div style="display:flex; align-items:center; gap:15px; margin-bottom:25px;">
    <img src="https://upload.wikimedia.org/wikipedia/commons/a/a5/Instagram_icon.png" width="55"/>
    <div>
        <div class="main-title">Instagram Reels Generator</div>
        <div class="subtitle">AI Script + Voice + Subtitles + Video</div>
    </div>
</div>
""", unsafe_allow_html=True)

# =========================
# INPUTS
# =========================
topic = st.text_input(
    "🔥 Enter Reel Topic",
    placeholder="Rome was not built in one day"
)

duration_choice = st.selectbox(
    "⏱️ Reel Duration",
    ["40 seconds (default)", "60 seconds"]
)

TARGET_DURATION = 40 if "40" in duration_choice else 60

if st.button("🚀 Generate Reel") and topic.strip():
    st.session_state.generated = True
    st.session_state.content = None
    st.session_state.final_video_bytes = None

# =========================
# MAIN PIPELINE
# =========================
if st.session_state.generated and st.session_state.content is None:

    st.info("⏳ Generating reel… please wait")

    clean_assets()
    run_id = uuid.uuid4().hex[:6]

    merged_video = OUTPUT_DIR / f"merged_{run_id}.mp4"
    voice_path = OUTPUT_DIR / f"voice_{run_id}.wav"
    subtitle_path = OUTPUT_DIR / f"subs_{run_id}.srt"
    final_video = OUTPUT_DIR / f"final_reel_{run_id}.mp4"

    # 1️⃣ AI CONTENT
    content = generate_reel_content(topic)

    # 2️⃣ FETCH VIDEOS
    fetcher = VideoFetcher(
        api_key=os.getenv("PEXELS_API_KEY"),
        save_dir=ASSETS_DIR
    )

    video_paths = fetcher.fetch_videos(
        query=content["keywords"][0],
        count=4
    )

    # 3️⃣ MERGE VIDEOS
    VideoMerger(video_paths, merged_video).merge()

    # 4️⃣ VOICEOVER
    generate_voiceover(
        text=content["script"],
        output_path=voice_path,
        target_duration=TARGET_DURATION
    )

    # 5️⃣ SUBTITLES
    generate_srt(
        script=content["script"],
        duration=TARGET_DURATION,
        output_path=subtitle_path
    )

    # 6️⃣ FINAL COMPOSITION (NO BG MUSIC ✅)
    compose_final_reel(
        video_path=merged_video,
        voice_path=voice_path,
        subtitle_path=subtitle_path,
        output_path=final_video,
        target_duration=TARGET_DURATION   # 👈 ADD THIS

    )

    # CACHE OUTPUT
    st.session_state.content = content
    st.session_state.final_video_path = final_video

    with open(final_video, "rb") as f:
        st.session_state.final_video_bytes = f.read()

# =========================
# OUTPUT
# =========================
if st.session_state.content:

    content = st.session_state.content

    st.success("✅ Reel ready!")

    col1, col2 = st.columns(2)

    with col1:
        caption = (
            f"{content['hook']}\n\n"
            f"{content['script']}\n\n"
            + " ".join(content["hashtags"])
        )

        st.subheader("📝 Caption")
        st.text(textwrap.dedent(caption))

        st.download_button(
            "⬇️ Download Caption",
            caption,
            file_name="caption.txt"
        )

    with col2:
        st.subheader("🎥 Preview")
        st.video(st.session_state.final_video_bytes)

        st.download_button(
            "⬇️ Download Reel",
            st.session_state.final_video_bytes,
            file_name="instagram_reel.mp4",
            mime="video/mp4"
        )
