#!/usr/bin/env python3
"""Fill prompt.md with one project's values and write its kickoff prompt.

    python3 fill.py projects/<name>     writes projects/<name>/kickoff-prompt.md
    python3 fill.py --check             checks that prompt.md, fields.md, the page's
                                        form and every project agree on the field list,
                                        and that the page shows the field guide's hints
                                        and examples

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


JS_STRING = r"'((?:[^'\\]|\\.)*)'"
PAGE_FIELD = re.compile(r"\{k:'([A-Z ]+)',t:" + JS_STRING + ",d:" + JS_STRING + ",ex:" + JS_STRING)
EXAMPLE = re.compile(r"^Example:[ \t]*\n?(.*?)(?:\n\s*\n|\Z)", re.S | re.M)


def unescape_js(text):
    return re.sub(r"\\(.)", lambda m: "\n" if m.group(1) == "n" else m.group(1), text)


def page_fields():
    """Map each field of the page's F list to its (hint, example)."""
    page = (ROOT / "page-template.html").read_text(encoding="utf-8")
    return {k: (unescape_js(d), unescape_js(ex)) for k, _title, d, ex in PAGE_FIELD.findall(page)}


def guide_fields():
    """Map each field of the field guide to its (hint, example)."""
    out = {}
    for name, body in read_values(ROOT / "fields.md").items():
        example = EXAMPLE.search(body)
        out[name] = (body.split("\n")[0].strip(), example.group(1).strip() if example else "")
    return out


def check():
    names = template_fields((ROOT / "prompt.md").read_text(encoding="utf-8"))
    want = set(names)
    problems = []
    guide, page = guide_fields(), page_fields()
    sources = {"fields.md": set(guide), "page-template.html F list": set(page)}
    for proj in sorted((ROOT / "projects").glob("*/fields.md")):
        sources[str(proj.relative_to(ROOT))] = set(read_values(proj))
    for where, got in sources.items():
        for k in sorted(want - got):
            problems.append(f"{where}: no entry for [[{k}]]")
        for k in sorted(got - want):
            problems.append(f"{where}: [[{k}]] is not a placeholder in prompt.md")
    for k in sorted(set(guide) & set(page)):
        for what, in_guide, on_page in zip(("hint", "example"), guide[k], page[k]):
            if in_guide != on_page:
                problems.append(f"[[{k}]]: the {what} in fields.md and in page-template.html differ")
    built = (ROOT / "page-template.html").read_text(encoding="utf-8").replace("@@PROMPT@@", "\n" + (ROOT / "prompt.md").read_text(encoding="utf-8"))
    if built != (ROOT / "index.html").read_text(encoding="utf-8"):
        problems.append("index.html is out of date: run python3 build.py")
    for proj in sorted((ROOT / "projects").glob("*/fields.md")):
        values = read_values(proj)
        template = (ROOT / "prompt.md").read_text(encoding="utf-8")
        out = proj.with_name("kickoff-prompt.md")
        if not out.exists() or out.read_text(encoding="utf-8") != fill(template, values):
            problems.append(f"{out.relative_to(ROOT)} is out of date: run python3 fill.py {proj.parent.relative_to(ROOT)}")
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
