def generate_srt(script: str, duration: int, output_path):
    lines = [l.strip() for l in script.split("\n") if l.strip()]
    per_line = duration / len(lines)

    def fmt(t):
        m, s = divmod(t, 60)
        return f"00:{int(m):02}:{int(s):02},000"

    with open(output_path, "w", encoding="utf-8") as f:
        t = 0
        for i, line in enumerate(lines, 1):
            f.write(f"{i}\n")
            f.write(f"{fmt(t)} --> {fmt(t + per_line)}\n")
            f.write(f"{line}\n\n")
            t += per_line
