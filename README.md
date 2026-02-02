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

Instagram-video-generator/
│
├── app.py # Streamlit app
├── script_prompt.txt # LLM prompt for script generation
├── video_merger.py # Video merging logic
├── audio_utils.py # Voice generation
├── subtitle_utils.py # SRT subtitle creation
├── final_composer.py # FFmpeg final video composition
├── assets/ # Static assets
├── output/ # Generated videos (ignored in git)
├── requirements.txt
└── README.md


---

## ⚠️ Current Limitations

- Stock video selection depends on availability
- Audio speed is fixed (can be optimized further)
- Designed primarily for short-form videos (Reels/Shorts)

---

## 🔮 Future Improvements

- 🎵 Background music selection & mixing
- 🎚 Adjustable voice speed and pitch control
- 🌍 Multi-language subtitle support
- 🧠 Smarter scene-to-duration allocation
- ☁️ Cloud deployment with storage (AWS / GCP)
- 📱 Direct Instagram posting via API
- 🎨 Custom fonts, transitions, and animations
- 🧩 User authentication and project history

---

## 💼 Use Case

- Content creators
- Social media managers
- Marketing teams
- AI-based video automation demos
- Resume & portfolio project

---

## 🧑‍💻 Author

**Shaik Abdul Shahansha**  
MCA Student | AI & Cloud Enthusiast  
LinkedIn: *(add your LinkedIn link)*  
GitHub: *(add your GitHub link)*

---

⭐ If you like this project, give it a star!
