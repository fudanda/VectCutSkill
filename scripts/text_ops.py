#!/usr/bin/env python3
import json
import os
import re
import sys
import urllib.error
import urllib.request
import urllib.parse
from pathlib import Path

BASE_URL = os.getenv("VECTCUT_BASE_URL", "https://open.vectcut.com/cut_jianying")
API_KEY = os.getenv("VECTCUT_API_KEY", "")
ROOT = Path(__file__).resolve().parents[1]
INTRO_ENUM = Path(os.getenv("INTRO_ENUM", str(ROOT / "references/enums/text_intro_types.json")))
OUTRO_ENUM = Path(os.getenv("OUTRO_ENUM", str(ROOT / "references/enums/text_outro_types.json")))
LOOP_ENUM = Path(os.getenv("LOOP_ENUM", str(ROOT / "references/enums/text_loop_anim_types.json")))
FONT_ENUM = Path(os.getenv("FONT_ENUM", str(ROOT / "references/enums/font_types.json")))

ACTION_ENDPOINT = {
    "add_text": "add_text",
    "add_subtitle": "add_subtitle",
    "add_text_template": "add_text_template",
    "search_artist": "artist/search_artist",
}


def fail(error, output=None, hint=None):
    data = {"success": False, "error": error, "output": output if output is not None else ""}
    if hint:
        data["hint"] = hint
    print(json.dumps(data, ensure_ascii=False))
    sys.exit(0)


def load_enum_names(path: Path):
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return {item.get("name") for item in data.get("items", []) if isinstance(item, dict) and item.get("name")}
    except Exception as e:
        fail(f"Failed to load enum file: {path}", {"exception": str(e)})


def parse_payload(raw):
    try:
        data = json.loads(raw)
    except Exception as e:
        fail("Invalid JSON payload", {"payload": raw, "exception": str(e)})
    if not isinstance(data, dict):
        fail("Payload must be a JSON object", {"payload": data})
    return data


def parse_json_response(raw_text):
    try:
        return json.loads(raw_text)
    except Exception:
        fail("Response is not valid JSON", {"raw_response": raw_text})


def known_error_hint(msg: str | None):
    if not msg:
        return None
    if "Unknown font" in msg or "font" in msg and "Unknown" in msg:
        return "font 非法，检查 references/enums/font_types.json"
    if "intro" in msg and "Unknown" in msg:
        return "intro_animation 非法，检查 references/enums/text_intro_types.json"
    if "outro" in msg and "Unknown" in msg:
        return "outro_animation 非法，检查 references/enums/text_outro_types.json"
    if "loop" in msg and "Unknown" in msg:
        return "loop_animation 非法，检查 references/enums/text_loop_anim_types.json"
    return None


def ensure_required_fields(action: str, payload: dict):
    def require(keys):
        missing = [k for k in keys if k not in payload or payload.get(k) in (None, "")]
        if missing:
            fail(f"Missing required fields for {action}: {', '.join(missing)}", {"payload": payload})

    if action == "add_text":
        require(["start", "end", "text"])
    elif action == "add_subtitle":
        require(["srt"])
    elif action == "add_text_template":
        require(["template_id"])
    elif action == "search_artist":
        require(["keyword", "offset"])


def ensure_text_enums_valid(payload: dict):
    if "font" in payload and payload.get("font"):
        names = load_enum_names(FONT_ENUM)
        if payload["font"] not in names:
            fail(f"Unknown font type: {payload['font']}", hint="检查 references/enums/font_types.json")

    if "intro_animation" in payload and payload.get("intro_animation"):
        names = load_enum_names(INTRO_ENUM)
        if payload["intro_animation"] not in names:
            fail(f"Unknown text intro type: {payload['intro_animation']}", hint="检查 references/enums/text_intro_types.json")

    if "outro_animation" in payload and payload.get("outro_animation"):
        names = load_enum_names(OUTRO_ENUM)
        if payload["outro_animation"] not in names:
            fail(f"Unknown text outro type: {payload['outro_animation']}", hint="检查 references/enums/text_outro_types.json")

    if "loop_animation" in payload and payload.get("loop_animation"):
        names = load_enum_names(LOOP_ENUM)
        if payload["loop_animation"] not in names:
            fail(f"Unknown text loop anim type: {payload['loop_animation']}", hint="检查 references/enums/text_loop_anim_types.json")


def call_api(action: str, endpoint: str, payload: dict):
    if not API_KEY:
        fail("VECTCUT_API_KEY is required")

    base = BASE_URL.rstrip("/")
    url = f"{base}/{endpoint.lstrip('/')}"

    body_payload = payload
    if action == "search_artist":
        keyword = str(payload.get("keyword"))
        offset = payload.get("offset")
        if isinstance(offset, bool):
            offset = int(offset)
        if isinstance(offset, (int, float)):
            offset = int(offset)
        else:
            try:
                offset = int(str(offset))
            except Exception:
                fail("offset must be an integer", {"payload": payload})

        qs = urllib.parse.urlencode({"keyword": keyword, "offset": offset})
        url = f"{url}?{qs}"
        body_payload = {}

    body = json.dumps(body_payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        url=url,
        data=body,
        method="POST",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Content-Type": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req) as resp:
            text = resp.read().decode("utf-8", errors="replace")
            status = resp.status
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", errors="replace")
        fail(f"HTTP error: {e.code}", {"raw_response": text})
    except urllib.error.URLError as e:
        fail("Network error", {"reason": str(e.reason)})
    except Exception as e:
        fail("Request failed", {"exception": str(e)})

    if status < 200 or status >= 300:
        fail(f"HTTP non-2xx: {status}", {"raw_response": text})

    data = parse_json_response(text)
    if not isinstance(data, dict):
        fail("JSON response must be an object", {"response": data})

    success = data.get("success")
    error_msg = data.get("error")
    output = data.get("output")

    if success is False or (isinstance(error_msg, str) and error_msg.strip()):
        hint = known_error_hint(error_msg if isinstance(error_msg, str) else None)
        fail(error_msg if error_msg else "Business error", output if output is not None else "", hint=hint)

    if action in {"add_text", "add_subtitle", "add_text_template"}:
        out = output if isinstance(output, dict) else None
        draft_id = out.get("draft_id") if out else None
        draft_url = out.get("draft_url") if out else None
        if not draft_id or not draft_url:
            fail("Missing key fields: output.draft_id/output.draft_url", {"response": data})

    if action == "search_artist":
        # expected: data.data.effect_item_list
        d = data.get("data") if isinstance(data, dict) else None
        d2 = d.get("data") if isinstance(d, dict) else None
        if not (isinstance(d2, dict) and "effect_item_list" in d2):
            fail("Missing key field: data.data.effect_item_list", {"response": data})

    print(json.dumps(data, ensure_ascii=False))


def main():
    if len(sys.argv) < 3:
        print("Usage: text_ops.py <add_text|add_subtitle|add_text_template|search_artist> '<json_payload>'")
        sys.exit(1)

    action = sys.argv[1]
    raw_payload = sys.argv[2]
    endpoint = ACTION_ENDPOINT.get(action)
    if not endpoint:
        print("Usage: text_ops.py <add_text|add_subtitle|add_text_template|search_artist> '<json_payload>'")
        sys.exit(1)

    payload = parse_payload(raw_payload)
    ensure_required_fields(action, payload)
    if action in {"add_text", "add_subtitle", "add_text_template"}:
        ensure_text_enums_valid(payload)
    call_api(action, endpoint, payload)


if __name__ == "__main__":
    main()
