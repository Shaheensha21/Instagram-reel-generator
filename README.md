# 🎬 AI-Powered Instagram Reel Generator

An end-to-end AI application that automatically generates Instagram Reels from a user prompt by creating a script, selecting visuals, generating voiceover audio, adding captions, and composing the final vertical video — all through a simple Streamlit UI.

---

## 🚀 Features

- 🧠 **AI Script Generation**
  - Generates short, engaging reel scripts (3–5 scenes)
  - Each scene includes on-screen text and visual keywords
  - Supports different tones and languages

- 🎥 **Automatic Video Creation**
  - Fetches and merges stock videos based on scene keywords
  - Outputs Instagram-ready vertical videos (9:16)

- 🔊 **AI Voiceover Generation**
  - Converts generated script into natural-sounding voice
  - Audio duration is matched with video duration
  - Optional silence padding for smooth ending

- 📝 **Auto Captions (Subtitles)**
  - Creates SRT subtitles automatically
  - Burned directly into the video using FFmpeg

- 🖥 **Streamlit User Interface**
  - Input topic, tone, language, and duration
  - One-click reel generation
  - Preview and download final video

---

## 🛠 Tech Stack

- **Python**
- **Streamlit** – UI
- **FFmpeg** – Video & audio processing
- **MoviePy** – Video merging
- **ElevenLabs API** – AI voice generation
- **LLM (Prompt-based)** – Script & scene generation
- **JSON-based scene control**

---

## 🧩 Project Workflow

1. User enters topic, tone, language, and target duration
2. AI generates a structured reel script (JSON)
3. Stock videos are selected using scene keywords
4. Voiceover audio is generated from script
5. Subtitles (SRT) are created automatically
6. Video + audio + captions are merged using FFmpeg
7. Final Instagram-ready reel is produced 🎉

---

## 📂 Project Structure

