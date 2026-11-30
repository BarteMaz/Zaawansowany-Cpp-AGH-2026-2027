#!/usr/bin/env python3
"""Advisory compilation of the C++ examples in a PR (```cpp blocks in .md files and .cpp files).

Never fails the PR: the result is a list of warnings with the compiler message.
A block can be skipped with a <!-- nie-kompiluj --> comment right before it, and the standard can be
changed with <!-- std=c++23 --> (default c++20). Module code (import/export module) is skipped.
User-facing messages are in Polish on purpose: the audience is the students.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

BASE = os.environ.get("GITHUB_BASE_REF", "master")
notes, warns = [], []


def changed():
    out = subprocess.run(
        ["git", "-c", "core.quotepath=false", "diff", "--name-only", "--diff-filter=AM", f"origin/{BASE}", "HEAD"],
        capture_output=True, text=True, check=True).stdout
    return [p for p in out.splitlines() if re.match(r"^group-[1-9]\d*/", p)]


def blocks(text):
    lines, i, out = text.split("\n"), 0, []
    while i < len(lines):
        if re.match(r"^```\s*(cpp|c\+\+)\s*$", lines[i]):
            ctx = " ".join(lines[max(0, i - 2):i])
            j, buf = i + 1, []
            while j < len(lines) and not lines[j].startswith("```"):
                buf.append(lines[j])
                j += 1
            out.append((i + 1, "\n".join(buf), ctx))
            i = j
        i += 1
    return out


def compile_(args, code=None):
    try:
        r = subprocess.run(["g++", "-fsyntax-only", "-Wall", *args], input=code, capture_output=True,
                           text=True, timeout=60)
    except subprocess.TimeoutExpired:
        return "przekroczono limit czasu kompilacji"
    if r.returncode == 0:
        return None
    first = next((l for l in r.stderr.splitlines() if "error" in l), r.stderr.splitlines()[0] if r.stderr else "")
    return first.strip()[:300]


def main():
    files = changed()
    checked = 0
    for p in files:
        path = Path(p)
        if path.suffix == ".md":
            for line, code, ctx in blocks(path.read_text(encoding="utf-8", errors="ignore")):
                if "nie-kompiluj" in ctx:
                    continue
                if re.search(r"^\s*(export\s+)?(module|import)\s+[\w.:]+\s*;", code, re.M):
                    notes.append(f"{p}:{line}: pominięto (moduły wymagają osobnej konfiguracji)")
                    continue
                std = (re.search(r"<!--\s*std=(c\+\+\d\d)\s*-->", ctx) or [None, "c++20"])[1]
                checked += 1
                res = compile_([f"-std={std}", "-x", "c++", "-"], code)
                if res:
                    warns.append((p, line, f"blok ```cpp nie kompiluje się jako samodzielny plik ({std}): {res}"))
        elif path.suffix == ".cpp":
            text = path.read_text(encoding="utf-8", errors="ignore")
            if re.search(r"^\s*(export\s+)?(module|import)\s+[\w.:]+\s*;", text, re.M):
                notes.append(f"{p}: pominięto (moduły)")
                continue
            checked += 1
            res = compile_(["-std=c++20", f"-I{path.parent}", p])
            if res:
                warns.append((p, 1, f"plik nie kompiluje się (c++20): {res}"))

    lines = ["### Kompilacja przykładów (ostrzegawczo, nie blokuje PR)", "",
             f"Sprawdzono fragmentów/plików: {checked}. Ostrzeżeń: {len(warns)}.", ""]
    for p, line, msg in warns:
        lines.append(f"- `{p}:{line}`: {msg}")
    lines += [""] + [f"- {n}" for n in notes]
    if warns:
        lines += ["", "Jeśli fragment jest celowo niepełny, poprzedź go komentarzem `<!-- nie-kompiluj -->`;",
                  "jeśli wymaga nowszego standardu, komentarzem `<!-- std=c++23 -->`."]
    summary = "\n".join(lines)
    print(summary)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(summary + "\n")
    for p, line, msg in warns:
        print(f"::warning file={p},line={line}::{msg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
