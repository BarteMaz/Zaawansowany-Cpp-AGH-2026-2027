#!/usr/bin/env python3
"""Check a pull request against the rules described in README.md.

Run by GitHub Actions (see .github/workflows/check-pr.yml) from the repository root.
Local test: python3 tools/check_pr.py --event event.json --base master [--offline]

Standard library only. Exit code 1 means errors (warnings never fail the check).
User-facing messages are in Polish on purpose: the audience is the students.
"""
import argparse
import base64
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import projects_index  # noqa: E402  (parse() validates an entry)

errors, warnings = [], []

BANNED_EXT = {".exe", ".o", ".obj", ".a", ".so", ".dll", ".out", ".zip", ".7z", ".rar", ".tar", ".gz"}
MAX_FILE = 2 * 1024 * 1024
MAX_TOTAL = 10 * 1024 * 1024
AI_WORDS = re.compile(r"\bAI\b|\bLLM\b|sztuczn|chatgpt|copilot|claude|gemini|cursor|bielik", re.I)


def err(msg, file=None):
    errors.append((msg, file))


def warn(msg, file=None):
    warnings.append((msg, file))


# ---------- helpers: PR description ----------

def clean(body):
    body = (body or "").replace("\r\n", "\n")
    return re.sub(r"<!--.*?-->", "", body, flags=re.S)


def sections(body):
    out, cur = {}, None
    for line in clean(body).split("\n"):
        m = re.match(r"^##\s+(.*?)\s*$", line)
        if m:
            cur = m.group(1).lower()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return {k: "\n".join(v) for k, v in out.items()}


def section(secs, prefix):
    for k, v in secs.items():
        if k.startswith(prefix):
            return v
    return None


def boxes(text):
    return [(m.group(1).lower() == "x", m.group(2).strip())
            for m in re.finditer(r"^\s*[-*]\s+\[([ xX])\]\s*(.*)$", text, re.M)]


def field(text, label):
    m = re.search(rf"^\s*(?:[-*]\s+)?{label}[^:\n]*:[ \t]*(.*)$", text, re.M | re.I)
    return None if m is None else m.group(1).strip()


# ---------- helpers: git ----------

def changed_files(base):
    out = subprocess.run(
        ["git", "-c", "core.quotepath=false", "diff", "--name-status", "--no-renames", f"origin/{base}", "HEAD"],
        capture_output=True, text=True, check=True).stdout
    return [(line[0], line.split("\t", 1)[1]) for line in out.splitlines() if "\t" in line]


def topic_names():
    readme = Path("README.md")
    if not readme.exists():
        return []
    return re.findall(r"^\|\s*\d+\s*\|[^|]*\|\s*`(\d\d_[a-z0-9_]+)`", readme.read_text(encoding="utf-8"), re.M)


def hygiene(paths):
    total = 0
    for p in paths:
        f = Path(p)
        if not f.is_file():
            continue
        size = f.stat().st_size
        total += size
        if f.suffix.lower() in BANNED_EXT:
            err("plik binarny/archiwum nie powinien trafiać do repozytorium", p)
        if size > MAX_FILE:
            err(f"plik ma {size // 1024} KB (limit {MAX_FILE // 1024} KB)", p)
        if f.suffix.lower() in {".md", ".cpp", ".hpp", ".h", ".txt", ".gift"}:
            try:
                text = f.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                err("plik nie jest poprawnym UTF-8", p)
                continue
            if f.suffix.lower() == ".md" and len(text.strip()) < 100:
                err("plik Markdown jest (prawie) pusty", p)
    if total > MAX_TOTAL:
        err(f"łączny rozmiar zmian to {total // 1024} KB (limit {MAX_TOTAL // 1024} KB)")


# ---------- lab materials ----------

def has_item(topic_dir, kind):
    d = Path(topic_dir)
    if kind == "materialy":
        names = ["materialy.md"]
    elif kind == "zadania":
        names = ["zadania.md"]
    else:
        return any(p.name.startswith("quiz.") for p in d.glob("quiz.*")) or (d / "quiz").is_dir()
    if any((d / n).is_file() for n in names):
        return True
    sub = d / kind
    return sub.is_dir() and any(p.is_file() for p in sub.rglob("*"))


def check_materials(n, title, body, changes):
    root = f"group-{n}/"
    outside = [p for _, p in changes if not p.startswith(root)]
    for p in outside[:10]:
        err(f"zmiana poza katalogiem {root} (w PR z materiałami wolno zmieniać tylko własną grupę)", p)
    if len(outside) > 10:
        err(f"... i {len(outside) - 10} kolejnych plików poza {root}")

    names = topic_names()
    topics, touched = set(), []
    for status, p in changes:
        if not p.startswith(root):
            continue
        parts = p[len(root):].split("/")
        if parts[-1] == ".gitkeep":
            continue
        if len(parts) == 1:
            err(f"plik musi leżeć w katalogu zagadnienia {root}NN_name/", p)
            continue
        topics.add(parts[0])
        if status == "D":
            warn("PR usuwa plik. Upewnij się, że to Wasza praca", p)
        else:
            touched.append(p)
    if not topics:
        err(f"PR nie dodaje żadnych plików w {root}NN_name/")
    for t in sorted(topics):
        if names and t not in names:
            err(f"katalog „{t}” nie występuje w tabeli „Program zajęć” w README.md "
                f"(dozwolone: {', '.join(names)})", f"{root}{t}")
        if t not in title:
            err(f"tytuł PR powinien zawierać nazwę katalogu zagadnienia „{t}”")
    hygiene(touched)

    secs = sections(body)

    topic_sec = section(secs, "zagadnienie")
    if topic_sec is None:
        err("w opisie PR brakuje sekcji „Zagadnienie” (użyj szablonu, który ładuje się przy tworzeniu PR)")
    else:
        for label in ("Numer i nazwa", "Grupa", "Autorzy"):
            v = field(topic_sec, label)
            if not v:
                err(f"w sekcji „Zagadnienie” uzupełnij pole „{label}”")
            elif label == "Grupa" and not re.search(rf"\b{n}\b", v):
                err(f"pole „Grupa” ({v}) nie zgadza się z grupą z tytułu PR (grupa-{n})")

    content_sec = section(secs, "zawartość")
    if content_sec is None:
        err("w opisie PR brakuje sekcji „Zawartość”")
    else:
        compiled_ticked = False
        for ticked, text in boxes(content_sec):
            low = text.lower()
            kind = ("materialy" if low.startswith("materiał") else
                    "zadania" if low.startswith("zadania") else
                    "quiz" if low.startswith("quiz") else None)
            if kind:
                present = any(has_item(f"{root}{t}", kind) for t in topics)
                if ticked and not present:
                    err(f"zaznaczono „{text[:40]}…”, ale w katalogu zagadnienia nie ma odpowiadających plików")
                if not ticked and present:
                    warn(f"w katalogu są pliki typu „{kind}”, a pole w sekcji „Zawartość” nie jest zaznaczone")
            elif "skompilowane" in low:
                compiled_ticked = ticked
        has_code = any(Path(p).suffix in {".cpp", ".hpp", ".h"} or
                       (p.endswith(".md") and "```cpp" in Path(p).read_text(encoding="utf-8", errors="ignore"))
                       for p in touched if Path(p).is_file())
        env = field(content_sec, "Środowisko")
        if has_code and not compiled_ticked:
            warn("w materiałach jest kod, a pole „przykłady skompilowane i uruchomione” nie jest zaznaczone")
        if compiled_ticked and not env:
            err("zaznaczono kompilację przykładów, więc podaj środowisko (kompilator, wersja, standard)")

    declaration = section(secs, "oświadczenie autorów")
    if declaration is None:
        err("w opisie PR brakuje sekcji „Oświadczenie autorów”")
    else:
        b = boxes(declaration)
        unticked = [t for ok, t in b if not ok]
        if len(b) < 5:
            err("sekcja „Oświadczenie autorów” została zmieniona (powinno być 5 pól do zaznaczenia)")
        if unticked:
            err(f"nie zaznaczono {len(unticked)} z {len(b)} pól w sekcji „Oświadczenie autorów” "
                f"(wszystkie są wymagane)")

    ai_sec = section(secs, "deklaracja użycia ai")
    if ai_sec is None:
        err("w opisie PR brakuje sekcji „Deklaracja użycia AI”")
    elif len(ai_sec.strip()) < 5:
        err("uzupełnij „Deklarację użycia AI” (także wtedy, gdy AI nie było używane: napisz to wprost)")


# ---------- project entries ----------

def http_get(url, token=None):
    headers = {"User-Agent": "pr-check"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as r:
        return r.status, r.read()


def check_repo_online(url, entry_path, offline):
    if offline:
        return
    token = os.environ.get("GITHUB_TOKEN")
    m = re.match(r"^https://github\.com/([^/]+)/([^/#?]+?)(?:\.git)?/?$", url)
    try:
        if m:
            owner, repo = m.groups()
            status, _ = http_get(f"https://api.github.com/repos/{owner}/{repo}", token)
            try:
                _, raw = http_get(f"https://api.github.com/repos/{owner}/{repo}/readme", token)
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    err("repozytorium projektu nie ma pliku README.md (wymagany przez kryteria zaliczenia)", entry_path)
                    return
                raise
            readme = base64.b64decode(json.loads(raw)["content"]).decode("utf-8", errors="ignore")
            if not AI_WORDS.search(readme):
                warn("w README projektu nie widać deklaracji użycia AI (nawet „nie używano AI” warto napisać)", entry_path)
        else:
            http_get(url)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            err(f"repozytorium „{url}” nie istnieje albo nie jest publiczne (HTTP 404)", entry_path)
        else:
            warn(f"nie udało się sprawdzić repozytorium (HTTP {e.code}); sprawdź ręcznie", entry_path)
    except Exception as e:  # network problems, API limits etc. must not block a PR
        warn(f"nie udało się sprawdzić repozytorium ({type(e).__name__}); sprawdź ręcznie", entry_path)


def norm_url(u):
    return re.sub(r"(\.git)?/*$", "", u.strip().lower())


def check_project(n, title, body, changes, offline):
    root = f"projects/group-{n}/"
    entries = [p for s, p in changes if s in "AM" and re.fullmatch(rf"{re.escape(root)}[^/]+\.md", p)]
    others = [p for _, p in changes if p not in entries]
    for p in others[:10]:
        err(f"w PR z projektem wolno zmieniać tylko jeden plik wpisu {root}<name>.md", p)
    if len(entries) != 1:
        err(f"PR z projektem musi dodawać dokładnie jeden plik {root}<name>.md (jest: {len(entries)})")
        return
    path = entries[0]
    name = Path(path).name
    if not projects_index.SLUG.match(name):
        err("nazwa pliku: małe litery, cyfry i myślniki, rozszerzenie .md", path)
    data, problems = projects_index.parse(Path(path))
    for p in problems:
        err(p, path)

    if data and not problems:
        url = norm_url(data["repository"])
        for other in Path("projects").glob("group-*/*.md"):
            if str(other) == path:
                continue
            d2, _ = projects_index.parse(other)
            if d2 and d2.get("repository") and norm_url(d2["repository"]) == url:
                err(f"to repozytorium jest już na liście ({other})", path)
        check_repo_online(data["repository"], path, offline)

    secs = sections(body)
    for prefix, label, skip_optional in (("lista kontrolna", "Lista kontrolna", True),
                                         ("zgoda na publikację", "Zgoda na publikację wpisu", False)):
        sec = section(secs, prefix)
        if sec is None:
            err(f"w opisie PR brakuje sekcji „{label}” (użyj szablonu project.md, patrz projects/README.md)")
            continue
        b = [(ok, t) for ok, t in boxes(sec) if not (skip_optional and t.lower().startswith("(opcjonalnie)"))]
        unticked = [t for ok, t in b if not ok]
        if not b:
            err(f"sekcja „{label}” nie zawiera pól do zaznaczenia")
        elif unticked:
            err(f"w sekcji „{label}” nie zaznaczono {len(unticked)} z {len(b)} wymaganych pól")


# ---------- main ----------

def report(kind):
    lines = [f"### Sprawdzenie pull requesta ({kind})", ""]
    if not errors and not warnings:
        lines.append("Wszystkie sprawdzane warunki są spełnione.")
    for label, items in (("Błędy (do poprawy przed włączeniem PR)", errors), ("Ostrzeżenia", warnings)):
        if items:
            lines += [f"**{label}:**", ""] + [f"- {m}" + (f" (`{f}`)" if f else "") for m, f in items] + [""]
    lines.append("Po poprawkach (nowy commit albo edycja opisu PR) sprawdzenie uruchomi się ponownie.")
    summary = "\n".join(lines)
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(summary + "\n")
    for level, items in (("error", errors), ("warning", warnings)):
        for m, f in items:
            print(f"::{level}{' file=' + f if f else ''}::{m}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--event", default=os.environ.get("GITHUB_EVENT_PATH"))
    ap.add_argument("--base", default=os.environ.get("GITHUB_BASE_REF", "master"))
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    pr = json.load(open(a.event, encoding="utf-8"))["pull_request"]
    title, body = pr.get("title") or "", pr.get("body") or ""

    m_proj = re.match(r"^\[project\]\[group-(\d+)\]\s+\S", title)
    m_mat = re.match(r"^\[group-(\d+)\]\s+\S", title)
    if not (m_proj or m_mat):
        err("tytuł PR ma mieć postać „[group-N] NN_english_name” (materiały) albo "
            "„[project][group-N] nazwa projektu” (projekt)")
        report("tytuł")
        return 1
    n = int((m_proj or m_mat).group(1))
    if n == 0:
        print("group-0 (materiały prowadzącego): sprawdzenie pominięte.")
        return 0
    if not Path(f"group-{n}").is_dir():
        err(f"nie ma katalogu group-{n} (dostępne grupy: " +
            ", ".join(sorted(p.name for p in Path(".").glob("group-*"))) + ")")
        report("tytuł")
        return 1

    changes = changed_files(a.base)
    if not changes:
        err("PR nie zawiera żadnych zmian względem gałęzi bazowej")
    elif m_proj:
        check_project(n, title, body, changes, a.offline)
    else:
        if any(p.startswith("projects/") for _, p in changes):
            err("PR z materiałami nie może zmieniać plików w projects/ (osobny PR i osobny szablon)")
        check_materials(n, title, body, changes)
    report("projekt" if m_proj else "materiały")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
