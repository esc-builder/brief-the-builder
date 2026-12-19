#!/usr/bin/env python3
"""Checks a build package: blanks, card shape, links, requirements, and private
details that slipped in. Standard library only. Changes nothing unless you pass
--index.

  python3 tools/check_package.py             check
  python3 tools/check_package.py --index     rebuild knowledge/INDEX.md, then check
  python3 tools/check_package.py --history   also search every past commit; run
                                             this before you make a repo public

Words that only you know are private (names, places, clients) go in a file called
.private-words, one per line. It is never committed.

Exit 0 = pass, 1 = problems. Warnings don't fail. It can't tell whether a reason
is good or a fact is true.
"""
import argparse
import csv
import datetime
import re
import subprocess
import sys
from pathlib import Path

KINDS = ["need", "idea", "tool", "something we built", "lesson"]
FREEDOM = ["Fixed", "Preferred", "Open", "Look, don't copy"]
EVIDENCE = ["tried", "happened to us", "read", "vendor's own page", "owner's words", "guess"]
FIELDS = ["Kind", "Freedom", "Parts", "Open it when", "Checked", "Evidence"]
SECTIONS = ["What we want", "Why", "What we know", "What you are free to change",
            "How we would know it works", "Not known"]
COLUMNS = ["id", "wanted", "firmness", "part", "home"]
FIRST_READ = ["AGENTS.md", "BRIEF.md", "GUIDE.md", "STATUS.md"]
NEEDED = FIRST_READ + ["knowledge/WORDS.md", "reference/requirements.csv"]
CARD_BLANK = "knowledge/card-template.md"
READ_LIMIT = 3000   # words; more than this costs the builder too much before it starts
STALE_DAYS = 120    # a card not looked at for this long gets a warning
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
    """Text of a file. Accepts the mark some Windows programs put at the start."""
    return path.read_text(encoding="utf-8-sig")


def head(text):
    return dict(re.findall(r"(?m)^- \*\*([^*:]+):\*\*[ \t]*(.*?)[ \t]*$", text.split("\n## ")[0]))


def parts(root):
    tail = read(root / "knowledge" / "WORDS.md").partition("\n## Parts\n")[2]
    return re.findall(r"(?m)^- \*\*([^*:]+):\*\*", tail)


def split(value):
    return [v.strip() for v in value.split(",") if v.strip()]


def is_date(value):
    try:
        return len(value) == 10 and bool(datetime.date.fromisoformat(value))
    except ValueError:
        return False


def agreed(value, today):
    """Why the owner's yes doesn't count yet, or nothing."""
    if value == "waiting":
        return "is waiting for the owner's yes"
    if not is_date(value):
        return "needs 'Owner agreed' with the date (YYYY-MM-DD), or 'waiting'"
    if datetime.date.fromisoformat(value) > today + datetime.timedelta(days=1):
        return "has an 'Owner agreed' date in the future"
    return ""


def leak_patterns(root):
    rules = {what: re.compile(rx) for what, rx in LEAKS.items()}
    words = root / ".private-words"
    if words.is_file():
        listed = [w.strip() for w in read(words).splitlines() if w.strip() and not w.startswith("#")]
        if listed:
            rules["a word from .private-words"] = re.compile(r"(?i)\b(?:" + "|".join(map(re.escape, listed)) + r")\b")
    return rules


def check_card(text, names, today):
    bad, f = [], head(text)
    if not re.match(r"# \S", text):
        bad.append("needs '# ' and a plain name on the first line")
    bad += [f"'{x}' is missing" for x in FIELDS if not f.get(x)]
    if f.get("Kind") and f["Kind"] not in KINDS:
        bad.append(f"'Kind' must be one of: {', '.join(KINDS)}")
    if f.get("Freedom") and f["Freedom"] not in FREEDOM:
        bad.append(f"'Freedom' must be one of: {'; '.join(FREEDOM)}")
    if f.get("Freedom") == "Fixed" and agreed(f.get("Owner agreed", ""), today):
        bad.append("this Fixed card " + agreed(f.get("Owner agreed", ""), today))
    if f.get("Freedom") == "Fixed" and "owner's words" not in split(f.get("Evidence", "")):
        bad.append("a Fixed card needs 'owner's words' as evidence. If they didn't say it, make it Preferred or Open")
    if f.get("Freedom") != "Fixed" and "Owner agreed" in f:
        bad.append("'Owner agreed' is only for Fixed cards")
    if f.get("Parts") and set(split(f["Parts"])) - set(names):
        bad.append(f"'Parts' may only use the names in knowledge/WORDS.md: {', '.join(names)}")
    if f.get("Checked") and not is_date(f["Checked"]):
        bad.append("'Checked' must be a date (YYYY-MM-DD)")
    if f.get("Evidence") and set(split(f["Evidence"])) - set(EVIDENCE):
        bad.append(f"'Evidence' must use: {', '.join(EVIDENCE)}")
    blocks = {p.partition("\n")[0].strip(): p.partition("\n")[2].strip() for p in re.split(r"(?m)^## ", text)[1:]}
    bad += [f"'{s}' is missing or empty" for s in SECTIONS if not blocks.get(s)]
    return bad


def index_text(root):
    rows = []
    for p in (root / "knowledge" / "cards").glob("*.md"):
        t = read(p)
        f = head(t)
        rows.append(((FREEDOM + [f.get("Freedom")]).index(f.get("Freedom")), p.name, t.split("\n", 1)[0][2:], f))
    out = ["# Cards", "", "Built by `python3 tools/check_package.py --index`. Open the cards for the part you are on.", "",
           "| Card | How free you are | Parts | Open it when |", "|---|---|---|---|"]
    out += [f"| [{title}](cards/{name}) | {f.get('Freedom')} | {f.get('Parts')} | {f.get('Open it when')} |"
            for _, name, title, f in sorted(rows, key=lambda r: r[:2])]
    return "\n".join(out) + "\n"


def check_requirements(root, names):
    out, seen = [], set()
    try:
        rows = list(csv.reader(read(root / "reference" / "requirements.csv").splitlines()))
    except UnicodeDecodeError:
        return [], 0    # reported with the other files
    if not rows or rows[0] != COLUMNS:
        return [f"requirements.csv: the first line must be {','.join(COLUMNS)}"], 0
    for n, r in enumerate(rows[1:], 2):
        where = f"requirements.csv:{n}"
        if len(r) != 5 or not all(c.strip() for c in r):
            out.append(f"{where}: needs five filled columns")
            continue
        rid, _, firm, part, home = r
        if rid in seen or not re.fullmatch(r"R\d{2,3}", rid):
            out.append(f"{where}: ids look like R01 and are used once")
        seen.add(rid)
        if firm not in FREEDOM:
            out.append(f"{where}: firmness must be one of: {'; '.join(FREEDOM)}")
        if set(split(part)) - set(names):
            out.append(f"{where}: part must use the names in knowledge/WORDS.md")
        if not (root / home).is_file():
            out.append(f"{where}: its home {home} does not exist")
        elif firm == "Fixed" and home.startswith("knowledge/cards/") and head(read(root / home)).get("Freedom") != "Fixed":
            out.append(f"{where}: Fixed here, but its card is not")
    return out, len(rows) - 1


def files(root):
    """Files that could be committed. Falls back to every file outside .git."""
    got = subprocess.run(["git", "-C", str(root), "ls-files", "-co", "--exclude-standard", "-z", "."],
                         capture_output=True, text=True, encoding="utf-8")
    if got.returncode == 0 and got.stdout:
        found = [root / f for f in got.stdout.split("\0") if f]
    else:
        found = [p for p in root.rglob("*") if ".git" not in p.relative_to(root).parts and p.name != ".private-words"]
    return sorted(p for p in found if p.is_file())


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
                out.add("history: commits carry their author's own email address. On GitHub, switch on 'Keep my email addresses private', "
                        "use the address it gives you, and start the history again before you make this public")
        elif line.startswith("+++ "):
            name = line[4:].removeprefix("b/")
        elif line.startswith("-") or name.endswith(SELF) and line.startswith("+"):
            continue
        else:
            text = line[1:] if line.startswith("+") else line
            out |= {f"history, commit {commit}: holds {what}" for what, rx in rules.items() if rx.search(text)}
    return sorted(out)


def check(root, history=False, today=None):
    """Returns problems, warnings, number of cards, number of requirements."""
    today = today or datetime.date.today()
    missing = [f"{f}: this file is missing" for f in NEEDED if not (root / f).is_file()]
    if missing:
        return missing, [], 0, 0
    problems, warnings, names = [], [], parts(root)
    if not names:
        problems.append("knowledge/WORDS.md: list at least one part under '## Parts'")
    rules = leak_patterns(root)
    guide = read(root / "GUIDE.md")
    cards = sorted((root / "knowledge" / "cards").glob("*.md"))
    if not cards:
        problems.append("knowledge/cards: no cards yet")
    for p in cards:
        rel, text = p.relative_to(root).as_posix(), read(p)
        problems += [f"{rel}: {b}" for b in check_card(text, names, today)]
        f = head(text)
        if f.get("Freedom") == "Fixed" and rel not in guide:
            problems.append(f"{rel}: a Fixed card must be linked from GUIDE.md, so nobody misses it")
        if is_date(f.get("Checked", "")) and (today - datetime.date.fromisoformat(f["Checked"])).days > STALE_DAYS:
            warnings.append(f"{rel}: last checked {f['Checked']}; look at its facts again")
    for p in files(root):
        rel = p.relative_to(root).as_posix()
        if p.name == ".private-words":
            problems.append(f"{rel}: would be committed; add it to .gitignore")
        if p.name == ".env" or p.name.startswith(".env.") and "example" not in p.name:
            problems.append(f"{rel}: files like this hold secrets; add it to .gitignore")
        if p.suffix not in TEXT:
            continue
        try:
            text = read(p)
        except UnicodeDecodeError:
            problems.append(f"{rel}: save it as UTF-8 text")
            continue
        if rel != SELF:
            for n, line in enumerate(text.splitlines(), 1):
                problems += [f"{rel}:{n}: holds {what}" for what, rx in rules.items() if rx.search(line)]
            blanks = len(re.findall(r"\[\[fill:", text))
            if blanks and rel != CARD_BLANK:
                problems.append(f"{rel}: {blanks} blank(s) still to fill; search for '[[fill:'")
        if p.suffix == ".md":
            for link in re.findall(r"\]\(([^)\s]+)\)", text):
                target = link.split("#")[0]
                if target and "://" not in link and not link.startswith("mailto:") and not (p.parent / target).exists():
                    problems.append(f"{rel}: broken link {link}")
    more, reqs = check_requirements(root, names)
    problems += more
    index = root / "knowledge" / "INDEX.md"
    if not index.is_file() or read(index) != index_text(root):
        problems.append("knowledge/INDEX.md is out of date: run with --index")
    words = first_words(root)
    brief = re.search(r"(?m)^\*\*Owner agreed to this brief:\*\*[ \t]*(.*?)[ \t]*$", read(root / "BRIEF.md"))
    if agreed(brief.group(1) if brief else "", today):
        problems.append("BRIEF.md: the line 'Owner agreed to this brief' " + agreed(brief.group(1) if brief else "", today))
    if "package being prepared" in read(root / "STATUS.md"):
        warnings.append("STATUS.md still says the package is being prepared; change it when the launch list is done")
    if words > READ_LIMIT:
        warnings.append(f"the files read first hold {words} words; aim for under {READ_LIMIT} and move detail into cards")
    if history:
        problems += check_history(root, rules)
    return problems, warnings, len(cards), reqs


def first_words(root):
    return sum(len(read(root / f).split()) for f in FIRST_READ if (root / f).is_file())


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a build package.")
    ap.add_argument("folder", nargs="?", default=Path(__file__).resolve().parents[1], type=Path, help="the package (default: this one)")
    ap.add_argument("--index", action="store_true", help="rebuild knowledge/INDEX.md first")
    ap.add_argument("--history", action="store_true", help="also search past commits for private details")
    args = ap.parse_args(argv)
    root = args.folder.resolve()
    if args.index:
        (root / "knowledge" / "INDEX.md").write_text(index_text(root), encoding="utf-8", newline="\n")
    problems, warnings, cards, reqs = check(root, args.history)
    for line in ["PROBLEM " + p for p in problems] + ["warning " + w for w in warnings]:
        print(line)
    print(f"{cards} cards, {reqs} requirements, {first_words(root)} words read first, {len(problems)} problems, {len(warnings)} warnings.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
