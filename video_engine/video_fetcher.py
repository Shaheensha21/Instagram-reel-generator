import requests
from pathlib import Path

class VideoFetcher:
    def __init__(self, api_key: str, save_dir="assets/videos"):
        self.api_key = api_key
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)

    def fetch_videos(self, query: str, count=4):
        headers = {
            "Authorization": self.api_key
        }

        params = {
            "query": query,
            "per_page": count,
            "orientation": "portrait"
        }

        response = requests.get(
            "https://api.pexels.com/videos/search",
            headers=headers,
            params=params
        )

        response.raise_for_status()
        data = response.json()

        video_paths = []

        for idx, video in enumerate(data["videos"]):
            video_url = video["video_files"][0]["link"]
            video_path = self.save_dir / f"clip_{idx+1}.mp4"

            print(f"⬇ Downloading {video_path.name}")

            with requests.get(video_url, stream=True) as r:
                r.raise_for_status()
                with open(video_path, "wb") as f:
                    for chunk in r.iter_content(chunk_size=8192):
                        f.write(chunk)

            video_paths.append(str(video_path))

        return video_paths
