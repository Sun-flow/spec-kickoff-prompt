#!/usr/bin/env python3
"""Build index.html: page-template.html with @@PROMPT@@ replaced by prompt.md. Run from the repo root."""
from pathlib import Path
root = Path(__file__).resolve().parent
prompt = (root / "prompt.md").read_text()
assert "</script" not in prompt.lower(), "prompt.md must not contain </script"
page = (root / "page-template.html").read_text().replace("@@PROMPT@@", "\n" + prompt)
(root / "index.html").write_text(page)
print("wrote index.html")
