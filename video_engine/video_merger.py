import subprocess
from pathlib import Path
import tempfile
import os


class VideoMerger:
    def __init__(self, video_paths, output_path="output/final_video.mp4"):
        self.video_paths = video_paths
        self.output_path = output_path

        # ✅ Explicit FFmpeg path (Windows safe)
        self.ffmpeg_path = r"C:\ffmpeg\bin\ffmpeg.exe"

        if not Path(self.ffmpeg_path).exists():
            raise FileNotFoundError("FFmpeg not found at C:\\ffmpeg\\bin\\ffmpeg.exe")

    def merge(self):
        print("🚀 Merging videos with FFmpeg (FAST MODE)...")

        # ✅ Create temporary concat file
        with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt") as f:
            for video in self.video_paths:
                abs_path = Path(video).resolve()

                if not abs_path.exists():
                    raise FileNotFoundError(f"Missing video: {abs_path}")

                f.write(f"file '{abs_path.as_posix()}'\n")

            list_file = f.name

        # ✅ Ensure output folder exists
        Path(self.output_path).parent.mkdir(parents=True, exist_ok=True)

        # ✅ FINAL FFmpeg command (Instagram Reels safe)
        cmd = [
            self.ffmpeg_path,
            "-y",

            "-f", "concat",
            "-safe", "0",
            "-i", list_file,

            # ✅ Stable Instagram Reel processing
            "-fps_mode", "cfr",
            "-r", "30",
            "-vf",
            "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920",

            "-c:v", "libx264",
            "-preset", "veryfast",
            "-crf", "23",
            "-pix_fmt", "yuv420p",
            "-movflags", "+faststart",

            self.output_path
       ]


        subprocess.run(cmd, check=True)

        # ✅ Cleanup temp file
        os.remove(list_file)

        print("✅ FINAL VIDEO CREATED:", self.output_path)
