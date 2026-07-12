import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path


if len(sys.argv) < 2:
    raise SystemExit("Usage: python3 api/render.py <fixture.md> [output.pdf]")

fixture_path = Path(sys.argv[1])
output_path = Path(sys.argv[2] if len(sys.argv) > 2 else "output.pdf")
api_key = os.environ.get("MD2PDF_API_KEY")

if not api_key:
    raise SystemExit("Set MD2PDF_API_KEY before running this example.")

payload = {
    "filename": output_path.stem,
    "markdown": fixture_path.read_text(encoding="utf-8"),
    "templateId": os.environ.get("MD2PDF_TEMPLATE_ID", "executive"),
}

custom_template_id = os.environ.get("MD2PDF_CUSTOM_TEMPLATE_ID")
if custom_template_id:
    payload["customTemplateId"] = custom_template_id

request = urllib.request.Request(
    "https://markdowntopdfconverter.com/api/v1/convert",
    data=json.dumps(payload).encode("utf-8"),
    headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    },
    method="POST",
)

try:
    with urllib.request.urlopen(request, timeout=60) as response:
        output_path.write_bytes(response.read())
except urllib.error.HTTPError as error:
    details = error.read().decode("utf-8", errors="replace")
    raise SystemExit(f"PDF generation failed ({error.code}): {details}") from error

print(f"Wrote {output_path}")
