def parse_scenes(script: dict, default_duration: int = 4):
    """
    Convert script JSON into structured scene objects
    """
    scenes = script.get("scenes", [])
    parsed = []

    for idx, scene in enumerate(scenes, start=1):
        parsed.append({
            "scene_id": idx,
            "text": scene["text"],
            "keyword": scene["keyword"],
            "duration": default_duration
        })

    return parsed
