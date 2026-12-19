#!/usr/bin/env python3
"""Tests for this kit. Standard library only.

  python3 tools/test_kit.py          run the tests
  python3 tools/test_kit.py --sync   copy the template's shared files into the example first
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
EXAMPLE = ROOT / "example"
SAME = ["AGENTS.md", "CLAUDE.md", ".gitignore", ".gitattributes", "reference/README.md", "tools/check_package.py"]
TODAY = datetime.date(2026, 12, 19)
sys.dont_write_bytecode = True


def load(path):
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


checker, new_package = load(ROOT / "template" / "tools" / "check_package.py"), load(ROOT / "tools" / "new_package.py")


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name).resolve() / "package"

    def example(self):
        shutil.copytree(EXAMPLE, self.dir)

    def edit(self, name, old, new):
        path = self.dir / name
        text = path.read_text(encoding="utf-8")
        self.assertIn(old, text)
        path.write_text(text.replace(old, new, 1), encoding="utf-8", newline="\n")

    def problems(self, **kw):
        return checker.check(self.dir, today=TODAY, **kw)[0]


class Example(Case):
    def test_passes_without_warnings(self):
        self.example()
        problems, warnings, counts = checker.check(self.dir, today=TODAY)
        self.assertEqual((problems, warnings), ([], []))
        self.assertGreater(counts["requirements"], 10)

    def test_shares_the_template_files(self):
        for name in SAME:
            self.assertEqual((ROOT / "template" / name).read_bytes(), (EXAMPLE / name).read_bytes(), f"{name} differs; run with --sync")

    def test_passes_for_its_stated_reasons(self):
        for name in re.findall(r"S\d", (EXAMPLE / "requirements.csv").read_text(encoding="utf-8")):
            self.assertIn(f"| {name} |", (EXAMPLE / "BRIEF.md").read_text(encoding="utf-8"))


class PlantedDefects(Case):
    """Each one must be caught."""
    REQ, FACT = "requirements.csv", "facts.csv"

    def caught(self, expected, name, old, new):
        self.example()
        self.edit(name, old, new)
        found = self.problems()
        self.assertTrue(any(expected in p for p in found), f"not caught: {expected}; got {found}")

    def test_blank(self): self.caught("blank(s) still to fill", "BRIEF.md", "A Windows clipboard manager", "[[fill: product]]")
    def test_missing_section(self): self.caught("section 'Authority' is missing", "BRIEF.md", "## Authority", "## Notes")
    def test_unsupported_constraint(self): self.caught("a constraint comes from the owner", self.REQ, "constraint,Content is never sent to a server outside the owner's computers,must,owner", "constraint,No images in the first version,default,preparer")
    def test_preparer_must(self): self.caught("can only be 'default'", self.REQ, "default,preparer", "must,preparer")
    def test_dropped_benchmark(self): self.caught("its parity is untracked", "BRIEF.md", "| Windows clipboard history |", "| Other Manager |")
    def test_unknown_benchmark(self): self.caught("is not in BRIEF.md, Benchmarks", self.REQ, "Ditto; CopyQ", "Ditto; Maccy")
    def test_area_without_requirement(self): self.caught("has no requirement", "BRIEF.md", "| lifecycle |", "| telemetry | x | y |\n| lifecycle |")
    def test_unknown_area(self): self.caught("is not in BRIEF.md, System", self.REQ, "R001,capture", "R001,engine")
    def test_wrong_strength(self): self.caught("strength must be one of", self.REQ, "must,owner", "fixed,owner")
    def test_wrong_basis(self): self.caught("basis must be one of", self.FACT, ",read,", ",proven,")
    def test_empty_cell(self): self.caught("filled columns", self.REQ, "Ditto; CopyQ,-,", "Ditto; CopyQ,,")
    def test_repeated_id(self): self.caught("used once", self.REQ, "R002", "R001")
    def test_acceptance_missing(self): self.caught("acceptance must be a check", self.REQ, "Imported counts and formats match a seeded source", "-")
    def test_fact_without_source(self): self.caught("needs a source", self.FACT, "assumed,-", "tested,-")
    def test_impossible_date(self): self.caught("checked must be a date", self.FACT, "2026-12-19", "2026-02-31")
    def test_broken_link(self): self.caught("broken link", "README.md", "](STATUS.md)", "](STATE.md)")
    def test_tracker(self): self.caught("a tracker number", "STATUS.md", "none", "PROJ-" + "123")
    def test_private_link(self): self.caught("a private link", "STATUS.md", "none", "https://docs.google" + ".com/x")
    def test_email(self): self.caught("an email address", "STATUS.md", "none", "sam@mail" + "box.de")
    def test_user_folder(self): self.caught("a user folder", "STATUS.md", "none", "C:\\Use" + "rs\\sam\\x")
    def test_key(self): self.caught("shaped like a key", "STATUS.md", "none", "ghp" + "_" + "a1" * 18)

    def test_ordinary_text_is_left_alone(self):
        self.example()
        self.edit("STATUS.md", "none", "https://club.example/home/welcome, COVID-19, logo@2x.png, UTF-16, noreply@mail" + "box.com")
        self.assertEqual(self.problems(), [])

    def test_missing_file(self):
        self.example()
        (self.dir / "facts.csv").unlink()
        self.assertEqual(self.problems(), ["facts.csv: this file is missing"])

    def test_file_saved_by_a_spreadsheet(self):
        self.example()
        path = self.dir / self.REQ
        text = path.read_text(encoding="utf-8")
        path.write_text(text, encoding="utf-8-sig")
        self.assertEqual(self.problems(), [])
        path.write_text(text.replace("owner's", "owner\u2019s"), encoding="cp1252")
        self.assertIn("requirements.csv: save it as UTF-8 text", self.problems())

    def test_secret_file(self):
        self.example()
        (self.dir / ".gitignore").unlink()
        (self.dir / ".env").write_text("X=1", encoding="utf-8")
        self.assertTrue(any("hold secrets" in p for p in self.problems()))

    def test_private_word(self):
        self.example()
        (self.dir / ".private-words").write_text("# mine\nClipstack\n", encoding="utf-8")
        self.assertTrue(any("from .private-words" in p for p in self.problems()))

    def test_stale_fact_and_long_reading_warn_only(self):
        self.example()
        self.edit("BRIEF.md", "## Deliverable", "word " * 3000 + "\n\n## Deliverable")
        problems, warnings, _ = checker.check(self.dir, today=datetime.date(2028, 1, 1))
        self.assertEqual(problems, [])
        self.assertTrue(any("last checked" in w for w in warnings) and any("hold" in w for w in warnings))


class History(Case):
    def git(self, *args, email="t@example.com"):
        subprocess.run(["git", "-C", str(self.dir), "-c", "user.name=t", "-c", f"user.email={email}", "-c", "commit.gpgsign=false", *args],
                       check=True, capture_output=True)

    def commit(self, message, **kw):
        self.git("add", ".")
        self.git("commit", "-qm", message, **kw)

    def test_finds_what_was_deleted_later(self):
        self.example()
        self.git("init", "-q")
        self.commit("First")
        self.assertEqual(self.problems(history=True), [])
        note = self.dir / "note.md"
        note.write_text("write to sam@mail" + "box.com\n", encoding="utf-8")
        self.commit("Second")
        note.unlink()
        self.commit("Third")
        self.assertEqual(self.problems(), [])
        self.assertTrue(any("history, commit" in p for p in self.problems(history=True)))

    def test_reports_an_author_address(self):
        self.example()
        self.git("init", "-q")
        self.commit("First", email="sam@mail" + "box.com")
        found = self.problems(history=True)
        self.assertTrue(len(found) == 1 and "personal author address" in found[0], found)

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
        for name in SAME + ["requirements.csv", "facts.csv", "STATUS.md"]:
            self.assertTrue((self.dir / name).exists(), name)
        self.assertTrue(any("still to fill" in p for p in self.problems()), "a blank package must not pass")
        self.assertRegex((self.dir / "README.md").read_text(encoding="utf-8"), r"v\d+\.\d+\.\d+")

    def test_never_overwrites(self):
        self.dir.mkdir()
        (self.dir / "README.md").write_text("mine", encoding="utf-8")
        with self.assertRaises(FileExistsError):
            new_package.make(self.dir)
        self.assertEqual([p.name for p in self.dir.iterdir()], ["README.md"])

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
        words = sum(len((ROOT / "template" / f).read_text(encoding="utf-8").split()) for f in ("AGENTS.md", "BRIEF.md", "STATUS.md"))
        self.assertLess(words, 900)


if __name__ == "__main__":
    if "--sync" in sys.argv:
        sys.argv.remove("--sync")
        for name in SAME:
            shutil.copyfile(ROOT / "template" / name, EXAMPLE / name)
    unittest.main()
