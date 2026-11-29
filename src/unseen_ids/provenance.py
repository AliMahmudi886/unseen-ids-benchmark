"""Inventory immutable local releases without opening archive members."""

import argparse
from datetime import date
from hashlib import file_digest
import json
from pathlib import Path


def inventory(root: Path) -> list[dict[str, str | int]]:
    if not root.is_dir() or root.is_symlink() or root.is_junction():
        raise ValueError("inventory root must be a local directory")
    entries = []
    for folder, dirs, files in root.walk(follow_symlinks=False, on_error=_raise):
        for name in sorted(dirs + files):
            path = folder / name
            if path.is_symlink() or path.is_junction():
                raise ValueError(f"linked path in release: {path.relative_to(root)}")
        for name in sorted(files):
            path = folder / name
            if path.suffix.lower() in {".crdownload", ".part", ".download", ".partial"}:
                raise ValueError(f"incomplete download in release: {path.relative_to(root)}")
            if not path.is_file():
                raise ValueError(f"non-regular asset: {path.relative_to(root)}")
            before = path.stat()
            with path.open("rb") as stream:
                digest = file_digest(stream, "sha256").hexdigest()
            after = path.stat()
            if (before.st_size, before.st_mtime_ns) != (after.st_size, after.st_mtime_ns):
                raise ValueError(f"file changed during inventory: {path.relative_to(root)}")
            entries.append(dict(
                path=path.relative_to(root).as_posix(),
                bytes=after.st_size,
                sha256=digest,
            ))
        dirs.sort()
    if not entries:
        raise ValueError("release contains no files")
    return entries


def _raise(error: OSError) -> None:
    raise error


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("inventory")
    create.add_argument("root", type=Path)
    create.add_argument("--dataset", required=True, choices=["cic-iot-2023", "ton-iot", "unsw-nb15"])
    create.add_argument("--release", required=True)
    create.add_argument("--acquired", required=True, type=date.fromisoformat)
    create.add_argument("--out", required=True, type=Path)
    verify = commands.add_parser("verify")
    verify.add_argument("root", type=Path)
    verify.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        if args.command == "inventory":
            if args.out.resolve().is_relative_to(args.root.resolve()):
                raise ValueError("manifest must be outside the inventoried release")
            if not args.release.strip():
                raise ValueError("release identifier cannot be empty")
            manifest = {
                "schema_version": 1,
                "dataset": args.dataset,
                "release": args.release,
                "acquired_date_utc": args.acquired.isoformat(),
                "files": inventory(args.root),
            }
            args.out.parent.mkdir(parents=True, exist_ok=True)
            payload = json.dumps(manifest, indent=2, ensure_ascii=False) + "\n"
            with args.out.open("x", encoding="utf-8") as stream:
                stream.write(payload)
        else:
            manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
            if not isinstance(manifest, dict) or manifest.get("schema_version") != 1:
                raise ValueError("unsupported manifest version")
            if manifest.get("files") != inventory(args.root):
                raise ValueError("release files differ from the manifest")
            print(f"Verified {len(manifest['files'])} assets")
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")


if __name__ == "__main__":
    main()
