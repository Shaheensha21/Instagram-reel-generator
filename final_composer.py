import subprocess
import json
from pathlib import Path


def get_video_duration(video_path: Path) -> float:
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json",
        str(video_path)
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    return float(json.loads(result.stdout)["format"]["duration"])


def compose_final_reel(
    video_path: Path,
    voice_path: Path,
    subtitle_path: Path,
    output_path: Path,
    target_duration: int
):
    video_path = video_path.resolve()
    voice_path = voice_path.resolve()
    subtitle_path = subtitle_path.resolve()
    output_path = output_path.resolve()

    # ✅ Get original video duration
    video_len = get_video_duration(video_path)

    # ✅ Calculate required loops
    loops = int(target_duration // video_len)
    if target_duration % video_len != 0:
        loops += 1

    # Windows-safe subtitle escaping
    subtitle_escaped = str(subtitle_path).replace("\\", "\\\\").replace(":", "\\:")

    cmd = [
        "ffmpeg", "-y",

        # 🔁 Loop only REQUIRED times
        "-stream_loop", str(loops - 1),
        "-i", str(video_path),

        "-i", str(voice_path),

        "-filter_complex",
        f"[0:v]subtitles='{subtitle_escaped}'[v];[1:a]apad[a]",

        "-map", "[v]",
        "-map", "[a]",

        "-c:v", "libx264",
        "-preset", "veryfast",
        "-pix_fmt", "yuv420p",

        "-c:a", "aac",
        "-b:a", "128k",

        "-movflags", "+faststart",

        # ✂️ Hard cut at target duration
        "-t", str(target_duration),

        str(output_path)
    ]

    subprocess.run(cmd, check=True)
