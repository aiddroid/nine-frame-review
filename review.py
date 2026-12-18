"""Build a 3 by 3 visual index from a local video with FFmpeg."""
import argparse
import math
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory


def sample_times(duration):
    if not math.isfinite(duration) or duration <= 0:
        raise ValueError("Expected a positive duration in seconds")
    return [(i + 0.5) * duration / 9 for i in range(9)]


def render(source, output):
    source = str(source.resolve(strict=True))
    seconds = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=duration", "-of", "csv=p=0", source
    ], text=True).strip()
    times = sample_times(float(seconds))
    ff = ["ffmpeg", "-nostdin", "-loglevel", "error", "-n"]
    with TemporaryDirectory() as folder:
        for i, t in enumerate(times):
            frame = Path(folder) / f"{i}.png"
            subprocess.run(ff + ["-ss", str(t), "-i", source, "-map", "0:v:0",
                "-frames:v", "1", "-vf",
                "scale=480:270:force_original_aspect_ratio=decrease,pad=480:270:(ow-iw)/2:(oh-ih)/2,setsar=1",
                str(frame)], check=True)
            if not frame.exists():
                raise ValueError(f"No frame at {t:.3f}s. Check duration or frame rate.")
        subprocess.run(ff + ["-start_number", "0", "-i", str(Path(folder) / "%d.png"),
            "-vf", "tile=3x3:padding=4:color=gray", "-frames:v", "1",
            str(output.resolve())], check=True)
    for row in range(0, 9, 3):
        print(" | ".join(f"{t:.3f}s" for t in times[row:row + 3]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("sheet", type=Path)
    args = parser.parse_args()
    if args.sheet.suffix.lower() != ".png":
        parser.error("Use a new .png output path")
    render(args.video, args.sheet)
