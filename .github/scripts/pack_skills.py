"""Build the individual, license-complete skill upload ZIPs."""
import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

root = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for skill in sorted((root / "skills").iterdir()):
        if not (skill / "SKILL.md").is_file():
            continue
        target = args.output / f"{skill.name}.zip"
        entries = {p.relative_to(skill).as_posix(): p for p in skill.rglob("*")
                   if p.is_file() and not p.is_symlink()
                   and all(not part.startswith(".") and part != "__pycache__"
                           for part in p.relative_to(skill).parts)}
        entries.update({name: root / name for name in ("LICENSE", "NOTICE")})
        with ZipFile(target, "w", compression=ZIP_DEFLATED) as bundle:
            for name, source in sorted(entries.items()):
                entry = ZipInfo(f"{skill.name}/{name}", date_time=(2026, 12, 2, 0, 0, 0))
                entry.external_attr = 0o644 << 16
                bundle.writestr(entry, source.read_bytes(), compress_type=ZIP_DEFLATED)
        print(target)


if __name__ == "__main__":
    main()
