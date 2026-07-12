#!/usr/bin/env bash
set -euo pipefail

fixture="${1:-}"
output="${2:-output.pdf}"

if [[ -z "$fixture" ]]; then
  echo "Usage: api/render.sh <fixture.md> [output.pdf]" >&2
  exit 1
fi

if [[ -z "${MD2PDF_API_KEY:-}" ]]; then
  echo "Set MD2PDF_API_KEY before running this example." >&2
  exit 1
fi

payload="$(
  jq -n \
    --arg markdown "$(<"$fixture")" \
    --arg templateId "${MD2PDF_TEMPLATE_ID:-executive}" \
    --arg filename "${output%.pdf}" \
    --arg customTemplateId "${MD2PDF_CUSTOM_TEMPLATE_ID:-}" \
    '{markdown: $markdown, templateId: $templateId, filename: $filename}
     + if $customTemplateId == "" then {} else {customTemplateId: $customTemplateId} end'
)"

curl --fail-with-body \
  https://markdowntopdfconverter.com/api/v1/convert \
  -H "Authorization: Bearer ${MD2PDF_API_KEY}" \
  -H "Content-Type: application/json" \
  --data "$payload" \
  --output "$output"

echo "Wrote $output"
