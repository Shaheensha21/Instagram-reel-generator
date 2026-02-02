# # from ai_content_generator import generate_reel_content
# # from video_engine.video_fetcher import VideoFetcher
# # from video_engine.video_merger import VideoMerger

# # PEXELS_API_KEY = "mmTSr7YwEk7GRi44jUws9n7JqGgwUjNGiI30SciaEPcdiwQ2i7rCgOug"

# # # 1️⃣ Generate AI content
# # content = generate_reel_content("Artificial Intelligence")

# # # 2️⃣ Fetch videos
# # fetcher = VideoFetcher(PEXELS_API_KEY)
# # videos = fetcher.fetch_videos(content["keywords"][0], count=4)

# # # 3️⃣ Merge videos (FFmpeg fast mode)
# # merger = VideoMerger(
# #     video_paths=videos,
# #     output_path="output/final_video.mp4"
# # )
# # merger.merge()


# from elevenlabs import ElevenLabs, voices

# client = ElevenLabs(api_key="YOUR_API_KEY")

# # Fetch voices directly
# all_voices = voices()
# for v in all_voices:
#     print(v.voice_id, v.name)
import os

video_path = "output/merged_17c7cb.mp4"
voice_path = "output/voice_17c7cb.wav"
subtitle_path = "output/subs_17c7cb.srt"

print("Video exists:", os.path.exists(video_path))
print("Voice exists:", os.path.exists(voice_path))
print("Subtitles exist:", os.path.exists(subtitle_path))
