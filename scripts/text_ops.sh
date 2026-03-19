#!/usr/bin/env bash
set -euo pipefail

BASE_URL="${VECTCUT_BASE_URL:-https://open.vectcut.com/cut_jianying}"
API_KEY="${VECTCUT_API_KEY:-}"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
INTRO_ENUM="${INTRO_ENUM:-${ROOT}/references/enums/text_intro_types.json}"
OUTRO_ENUM="${OUTRO_ENUM:-${ROOT}/references/enums/text_outro_types.json}"
LOOP_ENUM="${LOOP_ENUM:-${ROOT}/references/enums/text_loop_anim_types.json}"
FONT_ENUM="${FONT_ENUM:-${ROOT}/references/enums/font_types.json}"

usage() {
  echo "Usage: $0 <add_text|add_subtitle|add_text_template|search_artist> '<json_payload>'"
  exit 1
}

[[ -z "${API_KEY}" ]] && echo "ERROR: VECTCUT_API_KEY is required" && exit 1
[[ $# -lt 2 ]] && usage

ACTION="$1"
PAYLOAD="$2"

json_get() {
  local key="$1" data="$2"
  printf '%s' "$data" | tr -d '\n' | sed -n "s/.*\"${key}\"[[:space:]]*:[[:space:]]*\"\([^\"]*\)\".*/\1/p"
}

json_get_num() {
  local key="$1" data="$2"
  printf '%s' "$data" | tr -d '\n' | sed -n "s/.*\"${key}\"[[:space:]]*:[[:space:]]*\([0-9]\+\).*/\1/p"
}

case "$ACTION" in
  add_text) ENDPOINT="add_text" ;;
  add_subtitle) ENDPOINT="add_subtitle" ;;
  add_text_template) ENDPOINT="add_text_template" ;;
  search_artist) ENDPOINT="artist/search_artist" ;;
  *) usage ;;
esac

if [[ "$ACTION" == "add_text" ]]; then
  [[ -z "$(json_get text "$PAYLOAD")" ]] && echo '{"success":false,"error":"Missing required fields for add_text: text","output":""}' && exit 0
  [[ -z "$(json_get_num start "$PAYLOAD")" ]] && echo '{"success":false,"error":"Missing required fields for add_text: start","output":""}' && exit 0
  [[ -z "$(json_get_num end "$PAYLOAD")" ]] && echo '{"success":false,"error":"Missing required fields for add_text: end","output":""}' && exit 0
fi
if [[ "$ACTION" == "add_subtitle" ]]; then
  [[ -z "$(json_get srt "$PAYLOAD")" ]] && echo '{"success":false,"error":"Missing required fields for add_subtitle: srt","output":""}' && exit 0
fi
if [[ "$ACTION" == "add_text_template" ]]; then
  [[ -z "$(json_get template_id "$PAYLOAD")" ]] && echo '{"success":false,"error":"Missing required fields for add_text_template: template_id","output":""}' && exit 0
fi

if [[ "$ACTION" == "add_text" || "$ACTION" == "add_subtitle" || "$ACTION" == "add_text_template" ]]; then
  FONT="$(json_get font "$PAYLOAD")"
  if [[ -n "$FONT" ]] && ! grep -Fq "\"name\": \"${FONT}\"" "$FONT_ENUM"; then
    echo "{\"success\":false,\"error\":\"Unknown font type: ${FONT}\",\"output\":\"\",\"hint\":\"检查 references/enums/font_types.json\"}"
    exit 0
  fi
  INTRO="$(json_get intro_animation "$PAYLOAD")"
  if [[ -n "$INTRO" ]] && ! grep -Fq "\"name\": \"${INTRO}\"" "$INTRO_ENUM"; then
    echo "{\"success\":false,\"error\":\"Unknown text intro type: ${INTRO}\",\"output\":\"\",\"hint\":\"检查 references/enums/text_intro_types.json\"}"
    exit 0
  fi
  OUTRO="$(json_get outro_animation "$PAYLOAD")"
  if [[ -n "$OUTRO" ]] && ! grep -Fq "\"name\": \"${OUTRO}\"" "$OUTRO_ENUM"; then
    echo "{\"success\":false,\"error\":\"Unknown text outro type: ${OUTRO}\",\"output\":\"\",\"hint\":\"检查 references/enums/text_outro_types.json\"}"
    exit 0
  fi
  LOOP="$(json_get loop_animation "$PAYLOAD")"
  if [[ -n "$LOOP" ]] && ! grep -Fq "\"name\": \"${LOOP}\"" "$LOOP_ENUM"; then
    echo "{\"success\":false,\"error\":\"Unknown text loop anim type: ${LOOP}\",\"output\":\"\",\"hint\":\"检查 references/enums/text_loop_anim_types.json\"}"
    exit 0
  fi
fi

if [[ "$ACTION" == "search_artist" ]]; then
  KEYWORD="$(json_get keyword "$PAYLOAD")"
  OFFSET="$(json_get_num offset "$PAYLOAD")"
  [[ -z "$KEYWORD" ]] && echo '{"success":false,"error":"Missing required fields for search_artist: keyword","output":""}' && exit 0
  [[ -z "$OFFSET" ]] && echo '{"success":false,"error":"Missing required fields for search_artist: offset","output":""}' && exit 0
  URL="${BASE_URL%/}/${ENDPOINT}?keyword=$(python -c "import urllib.parse; print(urllib.parse.quote('''$KEYWORD'''))")&offset=${OFFSET}"
  curl --silent --show-error --location --request POST "$URL" \
    --header "Authorization: Bearer ${API_KEY}" \
    --header "Content-Type: application/json" \
    --data-raw "{}"
  echo
  exit 0
fi

curl --silent --show-error --location --request POST "${BASE_URL%/}/${ENDPOINT}" \
  --header "Authorization: Bearer ${API_KEY}" \
  --header "Content-Type: application/json" \
  --data-raw "${PAYLOAD}"
echo
