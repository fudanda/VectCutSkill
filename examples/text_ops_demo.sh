#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"

[[ -z "${VECTCUT_API_KEY:-}" ]] && echo "ERROR: VECTCUT_API_KEY is required" && exit 1

pick_random_enum() {
  local file="$1"
  grep -o '"name"[[:space:]]*:[[:space:]]*"[^"]*"' "$file" \
    | sed 's/.*"name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/' \
    | awk 'BEGIN{srand()} {a[NR]=$0} END{if(NR>0) print a[int(rand()*NR)+1]}'
}

json_get() {
  local key="$1" data="$2"
  printf '%s' "$data" | tr -d '\n' | sed -n "s/.*\"${key}\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"
}

FONT="$(pick_random_enum "${ROOT}/references/enums/font_types.json")"
INTRO="$(pick_random_enum "${ROOT}/references/enums/text_intro_types.json")"
OUTRO="$(pick_random_enum "${ROOT}/references/enums/text_outro_types.json")"
LOOP="$(pick_random_enum "${ROOT}/references/enums/text_loop_anim_types.json" || true)"
echo "Use font=${FONT}, intro=${INTRO}, outro=${OUTRO}, loop=${LOOP}"

echo "=== CREATE DRAFT ==="
CREATE_RES="$(curl --silent --show-error --location --request POST "${VECTCUT_BASE_URL:-https://open.vectcut.com/cut_jianying}/create_draft" \
  --header "Authorization: Bearer ${VECTCUT_API_KEY}" \
  --header "Content-Type: application/json" \
  --data-raw '{"name":"demo","width":1080,"height":1920}')"
echo "CREATE => ${CREATE_RES}"
DRAFT_ID="$(json_get draft_id "$CREATE_RES")"
[[ -z "$DRAFT_ID" ]] && echo "No draft_id, stop." && exit 1

echo "=== OPS DEMO: add_text ==="
PAYLOAD='{"text":"你好!Hello","start":0,"end":5,"draft_id":"__DRAFT_ID__","transform_y":0,"transform_x":0,"font":"__FONT__","font_color":"#FF0000","font_size":8,"track_name":"text_main","vertical":false,"font_alpha":1,"fixed_width":-1,"fixed_height":-1,"border_alpha":1,"border_color":"#000000","border_width":0,"background_color":"#000000","background_style":0,"background_alpha":0,"intro_animation":"__INTRO__","intro_duration":0.5,"outro_animation":"__OUTRO__","outro_duration":0.5,"loop_animation":"__LOOP__","loop_duration":1,"width":1080,"height":1920,"text_styles":[{"start":0,"end":2,"style":{"size":50,"bold":true,"italic":true,"underline":true,"color":"#00FF00"},"border":{"alpha":1,"color":"#FFFFFF","width":40},"font":"__FONT__"}]}'
PAYLOAD="${PAYLOAD//__FONT__/${FONT}}"
PAYLOAD="${PAYLOAD//__INTRO__/${INTRO}}"
PAYLOAD="${PAYLOAD//__OUTRO__/${OUTRO}}"
PAYLOAD="${PAYLOAD//__LOOP__/${LOOP}}"
PAYLOAD="${PAYLOAD//__DRAFT_ID__/${DRAFT_ID}}"
RES="$("${ROOT}/scripts/text_ops.sh" add_text "$PAYLOAD")"
echo "add_text => $RES"

echo "=== OPS DEMO: add_subtitle ==="
PAYLOAD='{"srt":"1\\n00:00:00,000 --> 00:00:04,433\\n你333好，我是孙观楠开发的剪映草稿助手。","draft_id":"__DRAFT_ID__","time_offset":0,"font_size":5,"font":"__FONT__","bold":false,"italic":false,"underline":false,"font_color":"#FFFFFF","vertical":false,"alpha":1,"border_alpha":1,"border_color":"#000000","border_width":0,"background_color":"#000000","background_style":0,"background_alpha":0,"transform_x":0,"transform_y":-0.8,"scale_x":1,"scale_y":1,"rotation":0,"track_name":"subtitle","width":1080,"height":1920}'
PAYLOAD="${PAYLOAD//__FONT__/${FONT}}"
PAYLOAD="${PAYLOAD//__DRAFT_ID__/${DRAFT_ID}}"
RES="$("${ROOT}/scripts/text_ops.sh" add_subtitle "$PAYLOAD")"
echo "add_subtitle => $RES"

echo "=== OPS DEMO: add_text_template ==="
PAYLOAD='{"template_id":"7393022390638251303"}'
RES="$("${ROOT}/scripts/text_ops.sh" add_text_template "$PAYLOAD")"
echo "add_text_template => $RES"

echo "=== OPS DEMO: search_artist ==="
PAYLOAD='{"keyword":"红色","offset":0}'
RES="$("${ROOT}/scripts/text_ops.sh" search_artist "$PAYLOAD")"
echo "search_artist => $RES"
