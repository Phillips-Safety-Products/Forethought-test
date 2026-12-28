from html import escape
from os import environ
from pathlib import Path
from shutil import copyfile
from uuid import UUID


root = Path(__file__).resolve().parents[1]
output = root / "_site"
key = environ.get("FORETHOUGHT_WIDGET_KEY", "").strip()
base_url = environ.get("PAGES_BASE_URL", "").rstrip("/")
if not key or not base_url:
    raise SystemExit("Set FORETHOUGHT_WIDGET_KEY and PAGES_BASE_URL before building.")

try:
    key = str(UUID(key))
except ValueError:
    raise SystemExit("FORETHOUGHT_WIDGET_KEY must be a UUID.") from None

output.mkdir(exist_ok=True)
copyfile(root / "index.html", output / "index.html")

for filename, workflow_tag in (
    ("phillips-safety.html", "phillips-forethought-chat"),
    ("rx-safety.html", "rx-forethought-chat"),
):
    page_url = escape(f"{base_url}/{filename}", quote=True)
    widget = f'''<noscript>Enable JavaScript to open the Forethought chat.</noscript>
    <script
      src="https://solve-widget.forethought.ai/embed.js"
      id="forethought-widget-embed-script"
      data-api-key="{key}"
      data-ft-current-url="{page_url}"
      data-ft-workflow-tag="{workflow_tag}"
      full-screen="true"
    ></script>'''
    template = (root / filename).read_text(encoding="utf-8")
    page = template.replace("<!-- FORETHOUGHT_WIDGET -->", widget)
    (output / filename).write_text(page, encoding="utf-8")
