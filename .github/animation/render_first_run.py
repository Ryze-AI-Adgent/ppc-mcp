"""Render actual CSV command output as a silent GIF. Pillow is only for rendering."""
import argparse
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("skill")
    parser.add_argument("options", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[2]
    base = root / "skills" / args.skill
    command = ["python", "first_run.py", "sample.csv", *args.options]
    sample = subprocess.run([sys.executable, *command[1:]], cwd=base, check=True, text=True, capture_output=True)
    rejected = subprocess.run([sys.executable, "first_run.py", "counterexample.csv", *args.options],
                              cwd=base, text=True, capture_output=True)
    if rejected.returncode != 2 or rejected.stdout:
        raise RuntimeError("Counterexample failed to produce the expected input rejection")
    (root / "examples/offline-first-run.md").write_text(
        f"# Local first-run transcript\n\nFrom the `skills/{args.skill}` folder with Python "
        f"{sys.version_info.major}.{sys.version_info.minor}. CSV data is synthetic.\n\n"
        f"```text\n> {' '.join(command)}\n{sample.stdout}[exit {sample.returncode}]\n\n"
        f"> {' '.join(command).replace('sample.csv', 'counterexample.csv')}\n"
        f"{rejected.stderr}[exit {rejected.returncode}]\n```\n", encoding="utf-8"
    )
    font = ImageFont.load_default(size=20)
    command_text = "> " + " ".join(command)
    frames = []
    output = [fragment for line in sample.stdout.splitlines()
              for fragment in textwrap.wrap(line, width=82, subsequent_indent="  ")]
    for count in range(len(output) + 1):
        frame = Image.new("RGB", (960, 330), "#0e1726")
        draw = ImageDraw.Draw(frame)
        draw.text((28, 22), "Local terminal | synthetic CSV", font=font, fill="#94d5fe")
        draw.text((28, 63), command_text, font=font, fill="#9de8b0")
        for i, line in enumerate(output[:count]):
            draw.text((28, 104 + 24 * i), line, font=font, fill="#ffffff")
        frames.append(frame)
    frames[0].save(root / "assets/features/offline-first-run.gif", save_all=True, append_images=frames[1:],
                   duration=[1400, *([325] * (len(frames) - 2)), 3900], loop=0)


if __name__ == "__main__":
    main()
