#!/usr/bin/env python3
"""Validate project entries and refresh the project list in projects/README.md.

  python3 tools/projects_index.py --check   # validate entries only
  python3 tools/projects_index.py           # validate + refresh the list

Entries live in projects/group-<N>/<name>.md and start with a front matter block between two
--- lines (see projects/entry_template.md). Only the standard library is used.
User-facing messages are in Polish on purpose: the audience is the students.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projects"
README = PROJECTS / "README.md"
START, END = "<!-- LIST:START -->", "<!-- LIST:END -->"

REQUIRED = ["name", "repository", "authors", "description", "libraries"]
OPTIONAL = ["topics"]
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*\.md$")
KEY = re.compile(r"^([a-z]+):\s*(.*)$")
ITEM = re.compile(r"^\s+-\s+(.*)$")


def parse(path):
    """Return (data, errors) for a single entry file."""
    errors = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None, ["plik musi zaczynać się linią ---"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, ["brak zamykającej linii --- nagłówka"]

    data, current = {}, None
    for number, line in enumerate(lines[1:end], start=2):
        if not line.strip():
            continue
        item = ITEM.match(line)
        key = KEY.match(line)
        if item and current == "libraries":
            data["libraries"].append(item.group(1).strip())
        elif key:
            current = key.group(1)
            if current not in REQUIRED + OPTIONAL:
                errors.append(f"linia {number}: nieznane pole „{current}” "
                              f"(dozwolone: {', '.join(REQUIRED + OPTIONAL)})")
                continue
            data[current] = [] if current == "libraries" else key.group(2).strip()
        else:
            errors.append(f"linia {number}: nie rozumiem tej linii: {line.strip()[:50]}")

    for key in REQUIRED:
        if key not in data or not data[key]:
            errors.append(f"brak pola „{key}”")
    for key, value in data.items():
        values = value if isinstance(value, list) else [value]
        if any("TODO" in v for v in values):
            errors.append(f"pole „{key}” zawiera TODO (uzupełnij je albo usuń, jeśli opcjonalne)")

    if "repository" in data and not data["repository"].startswith("https://"):
        errors.append("„repository” musi być pełnym adresem zaczynającym się od https://")
    if data.get("description") and not 20 <= len(data["description"]) <= 400:
        errors.append("„description” powinien mieć od 20 do 400 znaków")

    libraries = []
    for item_text in data.get("libraries", []):
        parts = [p.strip() for p in item_text.split("|")]
        if len(parts) < 2 or not parts[0] or not parts[1].startswith("https://"):
            errors.append(f"biblioteka „{item_text[:40]}”: format to  Nazwa | https://adres | opcjonalny komentarz")
            continue
        libraries.append((parts[0], parts[1], parts[2] if len(parts) > 2 else ""))
    data["libraries"] = libraries
    return data, errors


def collect():
    entries, ok = [], True
    for path in sorted(PROJECTS.glob("group-*/*.md")):
        rel = path.relative_to(ROOT)
        problems = []
        if not SLUG.match(path.name):
            problems.append("nazwa pliku: małe litery, cyfry i myślniki, rozszerzenie .md")
        data, errors = parse(path)
        problems += errors
        if problems:
            ok = False
            for problem in problems:
                print(f"BŁĄD {rel}: {problem}")
            continue
        group = int(re.search(r"group-(\d+)", path.parent.name).group(1))
        entries.append((group, data))
    return entries, ok


def render(entries):
    if not entries:
        return "_Brak wpisów._"
    out, current_group = [f"Liczba projektów: {len(entries)}", ""], None
    for group, entry in sorted(entries, key=lambda e: (e[0], e[1]["name"].casefold())):
        if group != current_group:
            current_group = group
            out += [f"### Grupa {group}", ""]
        libraries = ", ".join(
            f"[{name}]({url})" + (f" ({note})" if note else "") for name, url, note in entry["libraries"]
        )
        out.append(f"- **[{entry['name']}]({entry['repository']})** — {entry['description']}")
        details = [f"Biblioteki: {libraries}"]
        if entry.get("topics"):
            details.append(f"Zagadnienia z kursu: {entry['topics']}")
        details.append(f"Autorzy: {entry['authors']}")
        out.append("  " + " · ".join(details))
        out.append("")
    return "\n".join(out).rstrip()


def main():
    entries, ok = collect()
    if not ok:
        return 1
    if "--check" in sys.argv:
        print(f"OK: {len(entries)} wpis(ów) poprawnych.")
        return 0
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print(f"BŁĄD: w {README.relative_to(ROOT)} brakuje znaczników {START} / {END}")
        return 1
    head, rest = text.split(START, 1)
    _, tail = rest.split(END, 1)
    README.write_text(f"{head}{START}\n{render(entries)}\n{END}{tail}", encoding="utf-8")
    print(f"Zaktualizowano listę: {len(entries)} projekt(ów).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
