"""Render a local animation page to a GIF at 10 frames per second.

Usage: python render.py page.html out.gif seconds
Set CHROME to the Chrome or Chromium executable.
"""
import argparse
import os
from pathlib import Path
import shlex
import subprocess
from tempfile import TemporaryDirectory

from PIL import Image, ImageChops


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    parser.add_argument("out", type=Path)
    parser.add_argument("seconds", type=float)
    args = parser.parse_args()
    url = args.html.resolve(strict=True).as_uri()
    out = args.out.resolve()
    chrome = os.environ.get("CHROME", "chromium")
    extra_flags = shlex.split(os.environ.get("CHROME_FLAGS", ""))

    with TemporaryDirectory(prefix="skill-ryze-", dir=out.parent) as temp:
        scratch = Path(temp)
        browser = [
            chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--disable-background-networking", "--disable-component-update",
            "--no-first-run", "--force-device-scale-factor=1", "--window-size=1280,640",
            f"--user-data-dir={scratch / 'chrome'}", *extra_flags,
        ]
        frames = []
        for tick in range(int(args.seconds * 10) + 1):
            shot = scratch / f"{tick:03d}.png"
            result = subprocess.run(
                [*browser, f"--screenshot={shot}", f"{url}#t={tick / 10:.1f}"],
                capture_output=True, timeout=20,
            )
            if result.returncode or not shot.is_file():
                raise SystemExit(f"Frame {tick} failed: {result.stderr[-500:].decode(errors='replace')}")
            with Image.open(shot) as frame:
                frames.append(frame.convert("RGB"))

        while len(frames) > 1 and not ImageChops.difference(frames[-1], frames[-2]).getbbox():
            frames.pop()

        palette = frames[-1].quantize(colors=255, dither=Image.Dither.NONE)
        frames = [frame.quantize(palette=palette, dither=Image.Dither.NONE) for frame in frames]
        duration = [100] * len(frames)
        duration[-1] = 3000
        frames[0].save(
            out, save_all=True, append_images=frames[1:], duration=duration, loop=0, optimize=True,
        )


if __name__ == "__main__":
    main()
