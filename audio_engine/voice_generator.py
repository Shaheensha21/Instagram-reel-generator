import os
from elevenlabs import ElevenLabs

# =========================
# ELEVENLABS CLIENT
# =========================
ELEVEN_API_KEY = os.getenv("ELEVENLABS_API_KEY")

if not ELEVEN_API_KEY:
    raise ValueError("ELEVENLABS_API_KEY not set")

client = ElevenLabs(api_key=ELEVEN_API_KEY)

# 🔥 PUT YOUR REAL VOICE ID HERE
VOICE_ID = "Xb7hH8MSUJpSbSDYk0k2"  # <-- replace with YOUR copied ID

# =========================
# GENERATE VOICE
# =========================
def generate_voice(text: str, output_path):
    audio_stream = client.text_to_speech.convert(
        voice_id=VOICE_ID,
        model_id="eleven_multilingual_v2",
        text=text
    )

    with open(output_path, "wb") as f:
        for chunk in audio_stream:
            f.write(chunk)
