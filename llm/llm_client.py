import os
import json
from pathlib import Path
from google import genai


class LLMClient:
    def __init__(self, model: str = "gemini-2.5-flash"):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")

        self.client = genai.Client(api_key=api_key)
        self.model = model
        self.base_dir = Path(__file__).resolve().parent.parent

    def _load_prompt(self, filename: str) -> str:
        path = self.base_dir / "prompts" / filename
        return path.read_text(encoding="utf-8")

    def generate_script(self, idea: str, tone: str, language: str) -> dict:
        template = self._load_prompt("script_prompt.txt")

        prompt = template.format(
            tone=tone,
            language=language
        ) + f"\n\nUser Idea:\n{idea}"

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        text = response.text.strip()

        # remove markdown if present
        if "```" in text:
            text = text.split("```")[1].replace("json", "").strip()

        try:
            return json.loads(text)
        except Exception:
            print("\nRAW MODEL OUTPUT:\n", response.text)
            raise ValueError("Model did not return valid JSON")

    def generate_caption(self, script: dict) -> str:
        prompt = self._load_prompt("caption_prompt.txt")
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt + "\n\nScript:\n" + json.dumps(script)
        )
        return response.text.strip()

    def generate_hashtags(self, script: dict) -> str:
        prompt = self._load_prompt("hashtag_prompt.txt")
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt + "\n\nScript:\n" + json.dumps(script)
        )
        return response.text.strip()
