from typing import Dict

def generate_reel_content(topic: str) -> Dict:
    """
    Generates reel content for 40–60 sec Instagram videos
    """

    hook = f"You won’t believe this about {topic}…"

    script = f"""
Most people think {topic} is complicated.
But here’s the truth no one tells you.

In the next few years, {topic} will completely change
how we work, learn, and grow.

If you ignore it, you’ll struggle.
If you understand it, you’ll stay ahead.

So the real question is not
whether {topic} matters…

It’s whether YOU are ready for it.
"""

    keywords = [
        topic,
        "technology",
        "future",
        "career",
        "learning",
        "growth",
        "innovation"
    ]

    hashtags = [
        f"#{topic.replace(' ', '')}",
        "#AI",
        "#Future",
        "#TechReels",
        "#CareerGrowth",
        "#Learning",
        "#InstagramReels"
    ]

    return {
        "topic": topic,
        "duration": "40–60 seconds",
        "hook": hook.strip(),
        "script": script.strip(),
        "keywords": keywords,
        "hashtags": hashtags
    }


# 🔹 Test locally
if __name__ == "__main__":
    topic = "Artificial Intelligence"
    content = generate_reel_content(topic)

    print("\n🎬 HOOK:\n", content["hook"])
    print("\n📝 SCRIPT:\n", content["script"])
    print("\n🔑 KEYWORDS:\n", content["keywords"])
    print("\n#️⃣ HASHTAGS:\n", " ".join(content["hashtags"]))
