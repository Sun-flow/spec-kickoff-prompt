#!/usr/bin/env python3
"""Fill prompt.md with one project's values and write its kickoff prompt.

    python3 fill.py projects/<name>     writes projects/<name>/kickoff-prompt.md
    python3 fill.py --check             checks that prompt.md, fields.md, the page's
                                        form and every project agree on the field list

A project's values live in projects/<name>/fields.md, one "## FIELD NAME" heading
per placeholder, with the value as everything under the heading. Write "none" for a
field that does not apply. A missing or empty field stays as [[FIELD NAME]] in the
output, the same as on the live page, and is reported here.
Needs only Python 3. Run from anywhere.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PLACEHOLDER = re.compile(r"\[\[([A-Z ]+)\]\]")
HEADING = re.compile(r"^## (.+?)\s*$", re.M)


def template_fields(text):
    """Placeholder names in the order they first appear in the prompt."""
    return list(dict.fromkeys(PLACEHOLDER.findall(text)))


def read_values(path):
    """Map each '## NAME' heading of a fields file to the text under it, trimmed."""
    text = path.read_text(encoding="utf-8")
    parts = HEADING.split(text)
    return {name: body.strip() for name, body in zip(parts[1::2], parts[2::2])}


def fill(template, values):
    return PLACEHOLDER.sub(lambda m: values.get(m.group(1)) or m.group(0), template)


def page_fields():
    page = (ROOT / "page-template.html").read_text(encoding="utf-8")
    return re.findall(r"\{k:'([A-Z ]+)'", page)


def check():
    names = template_fields((ROOT / "prompt.md").read_text(encoding="utf-8"))
    want = set(names)
    problems = []
    sources = {"fields.md": set(read_values(ROOT / "fields.md")), "page-template.html F list": set(page_fields())}
    for proj in sorted((ROOT / "projects").glob("*/fields.md")):
        sources[str(proj.relative_to(ROOT))] = set(read_values(proj))
    for where, got in sources.items():
        for k in sorted(want - got):
            problems.append(f"{where}: no entry for [[{k}]]")
        for k in sorted(got - want):
            problems.append(f"{where}: [[{k}]] is not a placeholder in prompt.md")
    for p in problems:
        print("FAIL", p)
    print(f"{len(names)} placeholders, {len(sources)} field lists checked, {len(problems)} problems")
    return 1 if problems else 0


def main(argv):
    if argv == ["--check"]:
        return check()
    if len(argv) != 1:
        print(__doc__)
        return 2
    proj = Path(argv[0]).resolve()
    template = (ROOT / "prompt.md").read_text(encoding="utf-8")
    values = read_values(proj / "fields.md")
    out = fill(template, values)
    (proj / "kickoff-prompt.md").write_text(out, encoding="utf-8")
    missing = [k for k in template_fields(template) if not values.get(k)]
    print(f"wrote {(proj / 'kickoff-prompt.md').relative_to(ROOT)}")
    if missing:
        print("still empty:", ", ".join(missing))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
