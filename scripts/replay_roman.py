"""Re-create the three recorded Roman visual selections from NASA sources."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
from urllib.parse import urlsplit
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parent.parent


def read(name):
    return json.loads((ROOT / "data" / name).read_text())


def source_file(record, local_media, cache):
    url = record["media_file_url"]
    name = Path(urlsplit(url).path).name
    if local_media is None:
        cache.mkdir(parents=True, exist_ok=True)
        path = cache / name
        if not path.is_file():
            temporary = path.with_suffix(".partial")
            with urlopen(url, timeout=45) as response, temporary.open("wb") as output:
                shutil.copyfileobj(response, output)
            temporary.replace(path)
    else:
        path = local_media / name

    checksum = hashlib.sha256()
    with path.open("rb") as media:
        for chunk in iter(lambda: media.read(1024 * 1024), b""):
            checksum.update(chunk)
    if checksum.hexdigest() != record["sha256"]:
        raise ValueError(f"Source checksum mismatch: {path}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--media-dir", type=Path, help="Reuse the original NASA downloads")
    parser.add_argument("--output", type=Path, default=ROOT / "replay")
    parser.add_argument("--ffmpeg", default="ffmpeg")
    args = parser.parse_args()

    sources = {row["clip"]: row for row in read("roman-sources.json")}
    oracle = read("roman-spot5-intervention.json")
    automatic = read("roman-qwen-caption-spot5.json")
    fps = 24
    frame_count = round(oracle["oracle"]["duration_seconds"] * fps)
    versions = {
        "original": ("hardware", oracle["old_selected"]["selected_source_window"][0]),
        "retrieved-center": (
            automatic["replacement"]["source"],
            automatic["replacement"]["start_sec"],
        ),
        "human-window": (oracle["oracle"]["source"], oracle["oracle"]["start_sec"]),
    }
    args.output.mkdir(parents=True, exist_ok=True)
    for label, (source, start) in versions.items():
        path = source_file(sources[source], args.media_dir, args.output / "downloads")
        output = args.output / f"roman-{label}.mp4"
        subprocess.run(
            [
                args.ffmpeg, "-nostdin", "-y", "-v", "error", "-ss", str(start),
                "-i", str(path), "-map", "0:v:0", "-an", "-vf", f"fps={fps},scale=320:180",
                "-frames:v", str(frame_count), "-c:v", "libx264", "-crf", "18",
                "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(output),
            ],
            check=True,
        )
        print(f"{output}: {source} at {start:.3f}s, {frame_count} frames")


if __name__ == "__main__":
    main()
