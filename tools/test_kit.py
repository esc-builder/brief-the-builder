#!/usr/bin/env python3
"""Tests for this kit. Standard library only.

  python3 tools/test_kit.py          run the tests
  python3 tools/test_kit.py --sync   copy the template's checker into the example first
"""
import datetime
import importlib.util
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "template" / "tools" / "check_package.py"
EXAMPLE = ROOT / "example"
SAME = ["tools/check_package.py", "knowledge/ADDING.md", "knowledge/card-template.md", "CLAUDE.md", ".gitignore", ".gitattributes"]
sys.dont_write_bytecode = True


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker, new_package = load(CHECKER), load(ROOT / "tools" / "new_package.py")


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name).resolve() / "package"

    def example(self):
        shutil.copytree(EXAMPLE, self.dir)
        return self.dir

    def edit(self, name, old, new):
        path = self.dir / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")

    def problems(self, **kw):
        return checker.check(self.dir, **kw)[0]


class Example(Case):
    def test_passes_without_warnings(self):
        self.example()
        problems, warnings, cards, reqs = checker.check(self.dir, today=datetime.date(2026, 12, 19))
        self.assertEqual((problems, warnings), ([], []))
        self.assertGreater(cards, 3)
        self.assertGreater(reqs, 3)

    def test_shares_the_template_files(self):
        for name in SAME:
            self.assertEqual((ROOT / "template" / name).read_bytes(), (EXAMPLE / name).read_bytes(), f"{name} differs; run with --sync")

    def test_working_rules_keep_the_template_lines(self):
        template = [line for line in (ROOT / "template" / "AGENTS.md").read_text(encoding="utf-8").splitlines() if "[[fill:" not in line]
        example = (EXAMPLE / "AGENTS.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual([line for line in template if line not in example], [])


class PlantedMistakes(Case):
    """Each one must be caught. A checker that never fails checks nothing."""
    CARD = "knowledge/cards/no-scan-is-lost.md"

    def caught(self, expected, name, old, new):
        self.example()
        self.edit(name, old, new)
        found = self.problems()
        self.assertTrue(any(expected in p for p in found), f"not caught: {expected}; got {found}")

    def test_blank(self): self.caught("blank(s) still to fill", "BRIEF.md", "**Goal:**", "**Goal:** [[fill: goal]]")
    def test_wrong_freedom(self): self.caught("'Freedom' must be", self.CARD, "** Fixed", "** Mandatory")
    def test_fixed_without_yes(self): self.caught("needs 'Owner agreed'", self.CARD, "- **Owner agreed:** 2026-12-18\n", "")
    def test_fixed_still_waiting(self): self.caught("waiting for the owner's yes", self.CARD, "agreed:** 2026-12-18", "agreed:** waiting")
    def test_yes_in_the_future(self): self.caught("in the future", self.CARD, "agreed:** 2026-12-18", "agreed:** 2099-01-01")
    def test_brief_not_agreed(self): self.caught("'Owner agreed to this brief' is waiting", "BRIEF.md", "brief:** 2026-12-18", "brief:** waiting")
    def test_unfilled_card(self): self.caught("blank(s) still to fill", self.CARD, "designing the rename and the undo", "[[fill: the moment it helps]]")
    def test_impossible_date(self): self.caught("'Checked' must be a date", self.CARD, "- **Checked:** 2026-12-18", "- **Checked:** 2026-02-31")
    def test_wrong_evidence(self): self.caught("'Evidence' must use", self.CARD, "owner's words, read", "proven")
    def test_unknown_part(self): self.caught("'Parts' may only use", self.CARD, "** renaming", "** engine")
    def test_empty_section(self): self.caught("'Why' is missing or empty", self.CARD, "A scan may be the only copy, and the tax office can ask for it years later.", "")
    def test_fixed_not_in_guide(self): self.caught("must be linked from GUIDE.md", "GUIDE.md", "[no-scan-is-lost](knowledge/cards/no-scan-is-lost.md)", "none")
    def test_broken_link(self): self.caught("broken link", "README.md", "](LAUNCH.md)", "](START.md)")
    def test_old_index(self): self.caught("INDEX.md is out of date", self.CARD, "# No scan is ever lost or changed", "# New name")
    def test_missing_home(self): self.caught("does not exist", "reference/requirements.csv", "knowledge/cards/names-that-sort.md", "knowledge/cards/gone.md")
    def test_fixed_need_loose_card(self): self.caught("its card is not", "reference/requirements.csv", "ask\",Preferred", "ask\",Fixed")
    def test_repeated_id(self): self.caught("used once", "reference/requirements.csv", "R09", "R08")
    def test_tracker(self): self.caught("a tracker number", "STATUS.md", "none known", "see PROJ-" + "123.")
    def test_private_link(self): self.caught("a private link", "STATUS.md", "none known", "https://docs.google" + ".com/x")
    def test_email(self): self.caught("an email address", "STATUS.md", "none known", "sam@mail" + "box.de")
    def test_user_folder(self): self.caught("a user folder", "STATUS.md", "none known", "C:\\Use" + "rs\\sam\\x")
    def test_key(self): self.caught("shaped like a key", "STATUS.md", "none known", "ghp" + "_" + "a1" * 18)

    def test_says_which_line(self):
        self.example()
        self.edit("STATUS.md", "none known", "sam@mail" + "box.com")
        self.assertTrue(any(re.match(r"STATUS\.md:\d+: ", p) for p in self.problems()))

    def test_ordinary_text_is_left_alone(self):
        self.example()
        self.edit("STATUS.md", "none known", "https://club.example/home/welcome, COVID-19, logo@2x.png, UTF-16, noreply@mail" + "box.com")
        self.assertEqual(self.problems(), [])

    def test_missing_file(self):
        self.example()
        (self.dir / "STATUS.md").unlink()
        self.assertEqual(self.problems(), ["STATUS.md: this file is missing"])

    def test_file_saved_by_a_spreadsheet(self):
        self.example()
        path = self.dir / "reference" / "requirements.csv"
        text = path.read_text(encoding="utf-8")
        path.write_text(text, encoding="utf-8-sig")
        self.assertEqual(self.problems(), [])
        path.write_text(text.replace("phone photo", "phone photo \u2019"), encoding="cp1252")
        self.assertIn("reference/requirements.csv: save it as UTF-8 text", self.problems())

    def test_secret_file(self):
        self.example()
        (self.dir / ".gitignore").unlink()
        (self.dir / ".env").write_text("X=1", encoding="utf-8")
        self.assertTrue(any("hold secrets" in p for p in self.problems()))

    def test_private_word(self):
        self.example()
        (self.dir / ".private-words").write_text("# mine\nCorner Hardware\n", encoding="utf-8")
        self.assertTrue(any("from .private-words" in p for p in self.problems()))

    def test_old_card_and_long_reading_warn_only(self):
        self.example()
        self.edit("GUIDE.md", "### Not proven", "word " * 3000 + "\n\n### Not proven")
        problems, warnings, _, _ = checker.check(self.dir, today=datetime.date(2028, 1, 1))
        self.assertEqual(problems, [])
        self.assertTrue(any("last checked" in w for w in warnings) and any("files read first" in w for w in warnings))


class History(Case):
    def git(self, *args, email="t@example.com"):
        subprocess.run(["git", "-C", str(self.dir), "-c", "user.name=t", "-c", f"user.email={email}", "-c", "commit.gpgsign=false", *args],
                       check=True, capture_output=True)

    def test_finds_what_was_deleted_later(self):
        self.example()
        self.git("init", "-q")
        self.git("add", ".")
        self.git("commit", "-qm", "First")
        self.assertEqual(self.problems(history=True), [])
        note = self.dir / "note.md"
        note.write_text("write to sam@mail" + "box.com\n", encoding="utf-8")
        self.git("add", ".")
        self.git("commit", "-qm", "Second")
        note.unlink()
        self.git("add", ".")
        self.git("commit", "-qm", "Third")
        self.assertEqual(self.problems(), [])
        self.assertTrue(any("history, commit" in p for p in self.problems(history=True)))

    def test_explains_an_author_address(self):
        self.example()
        self.git("init", "-q")
        self.git("add", ".")
        self.git("commit", "-qm", "First", email="sam@mail" + "box.com")
        found = self.problems(history=True)
        self.assertTrue(len(found) == 1 and "Keep my email addresses private" in found[0], found)

    def test_private_words_file_must_be_ignored(self):
        self.example()
        self.git("init", "-q")
        (self.dir / ".private-words").write_text("zzz\n", encoding="utf-8")
        self.assertEqual(self.problems(), [])
        (self.dir / ".gitignore").unlink()
        self.assertTrue(any("would be committed" in p for p in self.problems()))


class NewPackage(Case):
    def test_copy_is_complete_and_named(self):
        new_package.make(self.dir, "Test Name")
        self.assertTrue((self.dir / "BRIEF.md").read_text(encoding="utf-8").startswith("# Test Name\n"))
        for name in (".gitignore", "CLAUDE.md", "tools/check_package.py", "knowledge/cards"):
            self.assertTrue((self.dir / name).exists(), name)
        found = self.problems()
        self.assertTrue(any("still to fill" in p for p in found) and any("this brief' is waiting" in p for p in found), "a blank package must not pass")
        self.assertRegex((self.dir / "README.md").read_text(encoding="utf-8"), r"version v\d+\.\d+\.\d+")

    def test_never_overwrites(self):
        self.dir.mkdir()
        (self.dir / "README.md").write_text("mine", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            new_package.make(self.dir)
        self.assertEqual([p.name for p in self.dir.iterdir()], ["README.md"])
        self.assertEqual((self.dir / "README.md").read_text(encoding="utf-8"), "mine")

    def test_refuses_inside_the_kit(self):
        with self.assertRaises(ValueError):
            new_package.make(ROOT / "mine")


class Kit(unittest.TestCase):
    def test_links_and_private_details(self):
        rules, bad = checker.leak_patterns(ROOT), []
        for p in checker.files(ROOT):
            rel = p.relative_to(ROOT).as_posix()
            if p.suffix not in checker.TEXT:
                continue
            text = p.read_text(encoding="utf-8")
            if not rel.endswith("tools/check_package.py"):
                bad += [f"{rel}: holds {what}" for what, rx in rules.items() if rx.search(text)]
            if p.suffix == ".md":
                for link in re.findall(r"\]\(([^)\s]+)\)", text):
                    if "://" not in link and not (p.parent / link.split("#")[0]).exists():
                        bad.append(f"{rel}: broken link {link}")
        self.assertEqual(bad, [])

    def test_history_holds_nothing_private(self):
        if (ROOT / ".git").exists():
            got = [p for p in checker.check_history(ROOT, checker.leak_patterns(ROOT)) if "needs a Git" not in p]
            self.assertEqual(got, [])

    def test_template_stays_small(self):
        words = sum(len((ROOT / "template" / f).read_text(encoding="utf-8").split()) for f in checker.FIRST_READ)
        self.assertLess(words, checker.READ_LIMIT * 0.6, "the blank files must leave room for the project")


if __name__ == "__main__":
    if "--sync" in sys.argv:
        sys.argv.remove("--sync")
        for name in SAME:
            shutil.copyfile(ROOT / "template" / name, EXAMPLE / name)
    unittest.main()
