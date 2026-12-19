#!/usr/bin/env python3
"""Validate a build package. Standard library only; changes nothing.

  python3 tools/check_package.py             structure, coverage, links, leaks
  python3 tools/check_package.py --history   also scan every past commit for leaks

Private terms go in .private-words, one per line; it must stay ignored by Git.
Exit 0 = pass, 1 = problems. It cannot judge whether a requirement is right,
complete or true: see PLAYBOOK.md step 7 in the kit for that.
"""
import argparse
import csv
import datetime
import re
import subprocess
import sys
from pathlib import Path

NEEDED = ["AGENTS.md", "BRIEF.md", "STATUS.md", "requirements.csv", "facts.csv"]
SECTIONS = ["Objective", "Deliverable", "Benchmarks", "System", "Critical scenarios", "Environment", "Authority", "Complete when"]
REQ = ["id", "area", "kind", "requirement", "strength", "origin", "benchmark", "start_from", "acceptance"]
FACT = ["id", "area", "fact", "basis", "source", "checked", "consequence"]
ALLOWED = {
    "kind": ["capability", "quality", "constraint"],
    "strength": ["must", "default"],
    "origin": ["owner", "external", "preparer"],
    "basis": ["tested", "read", "reported", "assumed"],
}
READ_LIMIT = 2500   # words in the prose files read first
STALE_DAYS = 120
TEXT = {".md", ".csv", ".py", ".js", ".mjs", ".ts", ".json", ".sql", ".yml", ".yaml", ".toml", ".ps1", ".sh", ".txt", ".html"}
LEAKS = {
    "a tracker number": r"(?<![\w-])(?!SHA-|UTF-|RFC-|CVE-|ISO-|CC-|GPT-|AES-|RSA-|COVID-)[A-Z]{2,6}-\d{2,}(?!\w|\.\d)",
    "a private link": r"(?i)(?:drive|docs)\.google\.com|claude\.ai/chat|chatgpt\.com/(?:c|g)/|notion\.so/|\.slack\.com/",
    "a user folder": r"(?i)[A-Z]:[\\/]+Users[\\/]+(?!<|you\b|name\b)\w+|(?<![\w.-])/(?:home|Users)/(?!<|you\b|name\b|user\b)\w+",
    "an email address": r"(?<![\w.+-])(?!noreply@|git@)[\w.+-]+@(?!example\.|users\.noreply\.)(?:[\w-]+\.)+(?!png\b|jpe?g\b|svg\b|gif\b|webp\b)[a-z]{2,}\b",
    "something shaped like a key": r"\b(?:gh[pousr]_\w{20,}|github_pat_\w{20,}|sk-[\w-]{20,}|AKIA[0-9A-Z]{16}|xox[abp]-[\w-]{10,}|AIza[\w-]{30,})|-----BEGIN [A-Z ]*PRIVATE KEY",
}
SELF = "tools/check_package.py"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def is_date(value):
    try:
        return len(value) == 10 and bool(datetime.date.fromisoformat(value))
    except ValueError:
        return False


def section(text, name):
    found = re.search(rf"(?ms)^## {re.escape(name)}[ \t]*\n(.*?)(?=^## |\Z)", text)
    return found.group(1).strip() if found else ""


def first_column(block):
    """First cell of each body row in the first Markdown table of a section."""
    rows = [line for line in block.splitlines() if line.startswith("|")]
    cells = [line.strip("|").split("|")[0].strip() for line in rows[2:]]
    return [re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", c) for c in cells if c]


def split(value):
    return [v.strip() for v in value.split(";") if v.strip() and v.strip() != "-"]


def table(root, name, columns, prefix):
    """Rows as dicts, plus structural problems."""
    try:
        rows = list(csv.reader(read(root / name).splitlines()))
    except UnicodeDecodeError:
        return [], []   # reported with the other files
    if not rows or rows[0] != columns:
        return [], [f"{name}: the header must be {','.join(columns)}"]
    out, bad, seen = [], [], set()
    for n, r in enumerate(rows[1:], 2):
        if len(r) != len(columns) or not all(c.strip() for c in r):
            bad.append(f"{name}:{n}: needs {len(columns)} filled columns; use - for none")
            continue
        row = dict(zip(columns, (c.strip() for c in r)), line=n)
        if row["id"] in seen or not re.fullmatch(prefix + r"\d{3}", row["id"]):
            bad.append(f"{name}:{n}: ids look like {prefix}001 and are used once")
        seen.add(row["id"])
        bad += [f"{name}:{n}: {c} must be one of: {', '.join(ok)}" for c, ok in ALLOWED.items() if c in row and row[c] not in ok]
        out.append(row)
    return out, bad + ([] if out else [f"{name}: no rows"])


def check_requirements(reqs, areas, benchmarks):
    bad = []
    for r in reqs:
        where = f"requirements.csv:{r['line']}"
        if r["origin"] == "preparer" and r["kind"] == "constraint":
            bad.append(f"{where}: a constraint comes from the owner or an external rule. Remove it, or get it decided")
        elif r["origin"] == "preparer" and r["strength"] == "must":
            bad.append(f"{where}: a preparer's own requirement can only be 'default'")
        if r["area"] not in areas:
            bad.append(f"{where}: area '{r['area']}' is not in BRIEF.md, System")
        bad += [f"{where}: benchmark '{b}' is not in BRIEF.md, Benchmarks" for b in split(r["benchmark"]) if b not in benchmarks]
        if r["acceptance"].lower() == r["requirement"].lower() or r["acceptance"] == "-":
            bad.append(f"{where}: acceptance must be a check, not a repeat")
    bad += [f"BRIEF.md: area '{a}' has no requirement" for a in areas if a not in {r["area"] for r in reqs}]
    used = {b for r in reqs for b in split(r["benchmark"])}
    bad += [f"BRIEF.md: benchmark '{b}' has no requirement, so its parity is untracked" for b in benchmarks if b not in used]
    return bad


def check_facts(facts, areas, today):
    bad, warn = [], []
    for f in facts:
        where = f"facts.csv:{f['line']}"
        if f["area"] != "all" and f["area"] not in areas:
            bad.append(f"{where}: area '{f['area']}' is not in BRIEF.md, System")
        if not is_date(f["checked"]):
            bad.append(f"{where}: checked must be a date (YYYY-MM-DD)")
        elif (today - datetime.date.fromisoformat(f["checked"])).days > STALE_DAYS:
            warn.append(f"{where}: last checked {f['checked']}; verify again")
        if f["source"] == "-" and f["basis"] != "assumed":
            bad.append(f"{where}: basis '{f['basis']}' needs a source")
    return bad, warn


def leak_patterns(root):
    rules = {what: re.compile(rx) for what, rx in LEAKS.items()}
    words = root / ".private-words"
    if words.is_file():
        listed = [w.strip() for w in read(words).splitlines() if w.strip() and not w.startswith("#")]
        if listed:
            rules["a word from .private-words"] = re.compile(r"(?i)\b(?:" + "|".join(map(re.escape, listed)) + r")\b")
    return rules


def files(root):
    """Files that could be committed. Falls back to every file outside .git."""
    got = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z", "."],
                         capture_output=True, text=True, encoding="utf-8")
    if got.returncode == 0 and got.stdout:
        found = [root / f for f in got.stdout.split("\0") if f]
    else:
        found = [p for p in root.rglob("*") if ".git" not in p.relative_to(root).parts and p.name != ".private-words"]
    return sorted(p for p in found if p.is_file())


def check_files(root, rules):
    out = []
    for p in files(root):
        rel = p.relative_to(root).as_posix()
        if p.name == ".private-words":
            out.append(f"{rel}: would be committed; add it to .gitignore")
        if p.name == ".env" or p.name.startswith(".env.") and "example" not in p.name:
            out.append(f"{rel}: files like this hold secrets; add it to .gitignore")
        if p.suffix not in TEXT or rel == SELF:
            continue
        try:
            text = read(p)
        except UnicodeDecodeError:
            out.append(f"{rel}: save it as UTF-8 text")
            continue
        for n, line in enumerate(text.splitlines(), 1):
            out += [f"{rel}:{n}: holds {what}" for what, rx in rules.items() if rx.search(line)]
        blanks = len(re.findall(r"\[\[fill:", text))
        if blanks:
            out.append(f"{rel}: {blanks} blank(s) still to fill; search for '[[fill:'")
        if p.suffix == ".md":
            for link in re.findall(r"\]\(([^)\s]+)\)", text):
                target = link.split("#")[0]
                if target and "://" not in link and not link.startswith("mailto:") and not (p.parent / target).exists():
                    out.append(f"{rel}: broken link {link}")
    return out


def check_history(root, rules):
    got = subprocess.run(["git", "-C", str(root), "log", "--all", "-p", "--no-color", "--format=commit %h%nauthor-line %ae%nmessage-line %B"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace")
    if got.returncode:
        return ["--history needs a Git repository with commits"]
    out, commit, name = set(), "", ""
    mail = rules["an email address"]
    for line in got.stdout.splitlines():
        if line.startswith("commit "):
            commit = line[7:]
        elif line.startswith("author-line "):
            if mail.search(line):
                out.add("history: commits carry a personal author address. Use a GitHub noreply address and rewrite the history before publishing")
        elif line.startswith("+++ "):
            name = line[4:].removeprefix("b/")
        elif line.startswith("-") or name.endswith(SELF) and line.startswith("+"):
            continue
        else:
            text = line[1:] if line.startswith("+") else line
            out |= {f"history, commit {commit}: holds {what}" for what, rx in rules.items() if rx.search(text)}
    return sorted(out)


def check(root, history=False, today=None):
    """Returns problems, warnings and counts."""
    today = today or datetime.date.today()
    missing = [f"{f}: this file is missing" for f in NEEDED if not (root / f).is_file()]
    if missing:
        return missing, [], {}
    rules, brief = leak_patterns(root), read(root / "BRIEF.md")
    problems = [f"BRIEF.md: section '{s}' is missing or empty" for s in SECTIONS if not section(brief, s)]
    areas, benchmarks = first_column(section(brief, "System")), first_column(section(brief, "Benchmarks"))
    reqs, bad = table(root, "requirements.csv", REQ, "R")
    problems += bad + check_requirements(reqs, areas, benchmarks)
    facts, bad = table(root, "facts.csv", FACT, "F")
    more, warnings = check_facts(facts, areas, today)
    problems += bad + more + check_files(root, rules)
    words = sum(len(read(root / f).split()) for f in NEEDED if f.endswith(".md"))
    if words > READ_LIMIT:
        warnings.append(f"AGENTS, BRIEF and STATUS hold {words} words; move detail into the tables or reference/")
    if history:
        problems += check_history(root, rules)
    return problems, warnings, {"requirements": len(reqs), "must": sum(r["strength"] == "must" for r in reqs), "facts": len(facts), "words": words}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Validate a build package.")
    ap.add_argument("folder", nargs="?", default=Path(__file__).resolve().parents[1], type=Path)
    ap.add_argument("--history", action="store_true", help="also scan past commits")
    args = ap.parse_args(argv)
    problems, warnings, counts = check(args.folder.resolve(), args.history)
    for line in ["PROBLEM " + p for p in problems] + ["warning " + w for w in warnings]:
        print(line)
    print(", ".join(f"{k}: {v}" for k, v in {**counts, "problems": len(problems), "warnings": len(warnings)}.items()))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
