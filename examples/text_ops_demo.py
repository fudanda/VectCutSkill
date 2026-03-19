#!/usr/bin/env python3
import json
import os
import random
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/text_ops.py"
BASE_URL = os.getenv("VECTCUT_BASE_URL", "https://open.vectcut.com/cut_jianying").rstrip("/")
API_KEY = os.getenv("VECTCUT_API_KEY", "")

FONT_ENUM = ROOT / "references/enums/font_types.json"
INTRO_ENUM = ROOT / "references/enums/text_intro_types.json"
OUTRO_ENUM = ROOT / "references/enums/text_outro_types.json"
LOOP_ENUM = ROOT / "references/enums/text_loop_anim_types.json"


def create_draft():
    url = f"{BASE_URL}/create_draft"
    req = urllib.request.Request(
        url=url,
        data=json.dumps({"name": "demo", "width": 1080,
                        "height": 1920}, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={"Authorization": f"Bearer {API_KEY}",
                 "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode('utf-8', errors='replace'))


def run_action(action, payload):
    out = subprocess.check_output(
        [sys.executable, str(SCRIPT), action, json.dumps(payload, ensure_ascii=False)], text=True
    )
    print(f"{action} => {out.strip()}")
    return json.loads(out)

def load_items(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return [x["name"] for x in data.get("items", []) if isinstance(x, dict) and x.get("name")]


def main():
    if not API_KEY:
        print("ERROR: VECTCUT_API_KEY is required")
        sys.exit(1)

    print("=== DEMO CATEGORY: text ===")

    fonts = load_items(FONT_ENUM)
    intros = load_items(INTRO_ENUM)
    outros = load_items(OUTRO_ENUM)
    loops = load_items(LOOP_ENUM)

    if not fonts:
        print("No font types found in enum files.")
        sys.exit(1)
    if not intros or not outros:
        print("No intro/outro types found in enum files.")
        sys.exit(1)

    font = random.choice(fonts)
    intro = random.choice(intros)
    outro = random.choice(outros)
    loop = random.choice(loops) if loops else None
    print(f"Use font={font}, intro={intro}, outro={outro}" + (f", loop={loop}" if loop else ""))

    create_res = create_draft()
    print('CREATE => ' + json.dumps(create_res, ensure_ascii=False))
    draft_id = ((create_res.get('output') or {}).get('draft_id')
                ) if isinstance(create_res, dict) else None
    if not draft_id:
        print('No draft_id, stop.')
        sys.exit(1)

    payload = {
        "text": "你好!Hello",
        "start": 0,
        "end": 5,
        "draft_id": "__DRAFT_ID__",
        "transform_y": 0,
        "transform_x": 0,
        "font": font,
        "font_color": "#FF0000",
        "font_size": 8,
        "track_name": "text_main",
        "vertical": False,
        "font_alpha": 1,
        "fixed_width": -1,
        "fixed_height": -1,
        "border_alpha": 1,
        "border_color": "#000000",
        "border_width": 0,
        "background_color": "#000000",
        "background_style": 0,
        "background_alpha": 0,
        "intro_animation": intro,
        "intro_duration": 0.5,
        "outro_animation": outro,
        "outro_duration": 0.5,
        "loop_animation": loop,
        "loop_duration": 1,
        "width": 1080,
        "height": 1920,
        "text_styles": [
            {
                "start": 0,
                "end": 2,
                "style": {
                    "size": 50,
                    "bold": True,
                    "italic": True,
                    "underline": True,
                    "color": "#00FF00"
                },
                "border": {
                    "alpha": 1,
                    "color": "#FFFFFF",
                    "width": 40
                },
                "font": font
            }
        ]
    }
    if payload.get("loop_animation") is None:
        payload.pop("loop_animation", None)
        payload.pop("loop_duration", None)
    payload['draft_id'] = draft_id
    run_action("add_text", payload)

    payload = {
        "srt": "1\\n00:00:00,000 --> 00:00:04,433\\n你333好，我是孙观楠开发的剪映草稿助手。",
        "draft_id": "__DRAFT_ID__",
        "time_offset": 0,
        "font_size": 5,
        "font": font,
        "bold": False,
        "italic": False,
        "underline": False,
        "font_color": "#FFFFFF",
        "vertical": False,
        "alpha": 1,
        "border_alpha": 1,
        "border_color": "#000000",
        "border_width": 0,
        "background_color": "#000000",
        "background_style": 0,
        "background_alpha": 0,
        "transform_x": 0,
        "transform_y": -0.8,
        "scale_x": 1,
        "scale_y": 1,
        "rotation": 0,
        "track_name": "subtitle",
        "width": 1080,
        "height": 1920
    }
    payload['draft_id'] = draft_id
    run_action("add_subtitle", payload)

    payload = {
        "template_id": "7393022390638251303",
        "draft_id": draft_id,
    }
    run_action("add_text_template", payload)

    payload = {"keyword": "红色", "offset": 0}
    run_action("search_artist", payload)


if __name__ == '__main__':
    main()
