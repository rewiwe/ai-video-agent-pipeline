#!/usr/bin/env python3
"""Turn a JSON shot list into six-part generation prompts + an FFmpeg file list.

Usage:
    python3 tools/shotlist.py examples/shots.json [--out DIR]

Input format:
    {
      "consistency_lock": "CHARACTER: ...\\nWARDROBE: ...",
      "shots": [
        {"id": "seg01", "subject": "...", "scene": "...", "camera": "...",
         "action": "...", "light": "...", "sound": "..."}
      ]
    }

Outputs (to stdout, or files with --out):
    prompts.txt   one six-part prompt per shot, consistency lock prepended
    filelist.txt  FFmpeg concat list referencing <shot id>.mp4 in order
"""

import argparse
import json
import sys
from pathlib import Path

PARTS = ("subject", "scene", "camera", "action", "light", "sound")
LABELS = {
    "subject": "Subject",
    "scene": "Scene",
    "camera": "Camera",
    "action": "Action",
    "light": "Light & texture",
    "sound": "Sound",
}


def build_prompt(shot: dict, lock: str = "") -> str:
    missing = [p for p in PARTS if not str(shot.get(p, "")).strip()]
    if missing:
        raise ValueError(f"shot {shot.get('id', '?')!r} missing parts: {', '.join(missing)}")
    lines = []
    if lock.strip():
        lines.append(lock.strip())
    lines += [f"{LABELS[p]}: {str(shot[p]).strip()}" for p in PARTS]
    return "\n".join(lines)


def build_prompts(data: dict) -> str:
    lock = data.get("consistency_lock", "")
    blocks = []
    for shot in data.get("shots", []):
        blocks.append(f"## {shot.get('id', 'shot')}\n{build_prompt(shot, lock)}")
    return "\n\n".join(blocks) + ("\n" if blocks else "")


def build_filelist(data: dict) -> str:
    return "".join(f"file '{shot['id']}.mp4'\n" for shot in data.get("shots", []))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("input", help="shot list JSON file")
    parser.add_argument("--out", help="directory to write prompts.txt and filelist.txt")
    args = parser.parse_args(argv)

    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    if not data.get("shots"):
        print("error: shot list has no shots", file=sys.stderr)
        return 1
    try:
        prompts = build_prompts(data)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    filelist = build_filelist(data)

    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "prompts.txt").write_text(prompts, encoding="utf-8")
        (out / "filelist.txt").write_text(filelist, encoding="utf-8")
        print(f"wrote {out / 'prompts.txt'} and {out / 'filelist.txt'}")
    else:
        print(prompts)
        print("--- filelist.txt ---")
        print(filelist, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
