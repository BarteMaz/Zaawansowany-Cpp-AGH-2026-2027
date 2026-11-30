#!/usr/bin/env python3
"""Sprawdza wpisy o projektach i odświeża listę w projekty/README.md.

  python3 tools/projects_index.py --check   # tylko walidacja wpisów
  python3 tools/projects_index.py           # walidacja + odświeżenie listy

Wpisy: projekty/grupa-<N>/<nazwa>.md (nagłówek między liniami ---, patrz projekty/szablon_wpisu.md).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROJECTS = ROOT / "projekty"
README = PROJECTS / "README.md"
START, END = "<!-- LISTA:START -->", "<!-- LISTA:END -->"

REQUIRED = ["nazwa", "repozytorium", "autorzy", "opis", "biblioteki"]
OPTIONAL = ["zagadnienia"]
SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*\.md$")
KEY = re.compile(r"^([a-z]+):\s*(.*)$")
ITEM = re.compile(r"^\s+-\s+(.*)$")


def parse(path):
    """Zwraca (dane, błędy) dla jednego wpisu."""
    errors = []
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None, ["plik musi zaczynać się linią ---"]
    try:
        end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    except StopIteration:
        return None, ["brak zamykającej linii --- nagłówka"]

    data, current = {}, None
    for n, line in enumerate(lines[1:end], start=2):
        if not line.strip():
            continue
        m_item = ITEM.match(line)
        m_key = KEY.match(line)
        if m_item and current == "biblioteki":
            data["biblioteki"].append(m_item.group(1).strip())
        elif m_key:
            current = m_key.group(1)
            if current not in REQUIRED + OPTIONAL:
                errors.append(f"linia {n}: nieznane pole „{current}”")
                continue
            data[current] = [] if current == "biblioteki" else m_key.group(2).strip()
        else:
            errors.append(f"linia {n}: nie rozumiem tej linii: {line.strip()[:50]}")

    for key in REQUIRED:
        if key not in data or not data[key]:
            errors.append(f"brak pola „{key}”")
    for key, value in data.items():
        values = value if isinstance(value, list) else [value]
        if any("TODO" in v for v in values):
            errors.append(f"pole „{key}” zawiera TODO (uzupełnij je albo usuń, jeśli opcjonalne)")

    if "repozytorium" in data and not data["repozytorium"].startswith("https://"):
        errors.append("„repozytorium” musi być pełnym adresem zaczynającym się od https://")
    if data.get("opis") and not 20 <= len(data["opis"]) <= 400:
        errors.append("„opis” powinien mieć od 20 do 400 znaków")

    libs = []
    for item in data.get("biblioteki", []):
        parts = [p.strip() for p in item.split("|")]
        if len(parts) < 2 or not parts[0] or not parts[1].startswith("https://"):
            errors.append(f"biblioteka „{item[:40]}”: format to  Nazwa | https://adres | opcjonalny komentarz")
            continue
        libs.append((parts[0], parts[1], parts[2] if len(parts) > 2 else ""))
    data["biblioteki"] = libs
    return data, errors


def collect():
    entries, ok = [], True
    for path in sorted(PROJECTS.glob("grupa-*/*.md")):
        rel = path.relative_to(ROOT)
        problems = []
        if not SLUG.match(path.name):
            problems.append("nazwa pliku: małe litery, cyfry i myślniki, rozszerzenie .md")
        data, errors = parse(path)
        problems += errors
        if problems:
            ok = False
            for p in problems:
                print(f"BŁĄD {rel}: {p}")
            continue
        group = int(re.search(r"grupa-(\d+)", path.parent.name).group(1))
        entries.append((group, data))
    return entries, ok


def render(entries):
    if not entries:
        return "_Brak wpisów._"
    out, group = [f"Liczba projektów: {len(entries)}", ""], None
    for g, d in sorted(entries, key=lambda e: (e[0], e[1]["nazwa"].casefold())):
        if g != group:
            group = g
            out += [f"### Grupa {g}", ""]
        libs = ", ".join(
            f"[{name}]({url})" + (f" ({note})" if note else "") for name, url, note in d["biblioteki"]
        )
        out.append(f"- **[{d['nazwa']}]({d['repozytorium']})** — {d['opis']}")
        details = [f"Biblioteki: {libs}"]
        if d.get("zagadnienia"):
            details.append(f"Zagadnienia z kursu: {d['zagadnienia']}")
        details.append(f"Autorzy: {d['autorzy']}")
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
