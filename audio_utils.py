import subprocess
import json
from pathlib import Path
from audio_engine.voice_generator import generate_voice


# =========================
# GET AUDIO DURATION
# =========================
def get_audio_duration(audio_path: Path) -> float:
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "json",
        str(audio_path)
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    data = json.loads(result.stdout)

    return float(data["format"]["duration"])


# =========================
# FIT AUDIO TO DURATION
# =========================
def fit_audio_to_duration(input_audio: Path, target_seconds: int, output_audio: Path):
    audio_len = get_audio_duration(input_audio)

    SLOW_FACTOR = 0.93  # 👈 slow speech slightly (natural)

    adjusted_len = audio_len / SLOW_FACTOR

    if adjusted_len > target_seconds:
        # compress slightly if still too long
        speed = adjusted_len / target_seconds
        tempo = max(0.85, min(1.1, speed * SLOW_FACTOR))
    else:
        tempo = SLOW_FACTOR

    cmd = [
        "ffmpeg", "-y",
        "-i", str(input_audio),
        "-filter:a", f"atempo={tempo:.2f},apad",
        "-t", str(target_seconds),
        str(output_audio)
    ]

    subprocess.run(cmd, check=True)


# =========================
# FULL VOICEOVER PIPELINE
# =========================
def generate_voiceover(text: str, output_path: Path, target_duration: int):
    temp_audio = output_path.with_suffix(".raw.wav")

    generate_voice(text=text, output_path=temp_audio)

    fit_audio_to_duration(
        input_audio=temp_audio,
        target_seconds=target_duration,
        output_audio=output_path
    )

    if temp_audio.exists():
        temp_audio.unlink()
