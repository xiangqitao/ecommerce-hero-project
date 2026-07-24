#!/usr/bin/env python3
"""Composite locked ecommerce overlays over a generated square background plate."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image


SKILL_ROOT = Path(__file__).resolve().parents[1]
ASSETS = SKILL_ROOT / "assets"
CONFIG = ASSETS / "template-layout.json"


def versioned_path(path: Path) -> Path:
    if not path.exists():
        return path
    index = 2
    while True:
        candidate = path.with_name(f"{path.stem}-v{index}{path.suffix}")
        if not candidate.exists():
            return candidate
        index += 1


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--plate", required=True, type=Path)
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument(
        "--overwrite",
        action="store_true",
        help="Replace an existing output instead of creating a versioned sibling.",
    )
    args = parser.parse_args()

    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    width = int(config["canvas"]["width"])
    height = int(config["canvas"]["height"])

    plate = Image.open(args.plate).convert("RGB")
    if plate.size != (width, height):
        plate = plate.resize((width, height), Image.Resampling.LANCZOS)

    result = plate.copy()
    for key in ("left_overlay", "bottom_overlay"):
        item = config[key]
        overlay = Image.open(ASSETS / item["file"]).convert("RGB")
        result.paste(overlay, (int(item["x"]), int(item["y"])))

    output = args.out if args.overwrite else versioned_path(args.out)
    output.parent.mkdir(parents=True, exist_ok=True)
    result.save(output, format="PNG", optimize=True)
    print(output.resolve())


if __name__ == "__main__":
    main()
