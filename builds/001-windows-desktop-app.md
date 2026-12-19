# Build 001: a Windows desktop app

- **Kit version:** the package was made before this kit existed. The kit was made from it.
- **Dates:** package ready 2026-12-18
- **Builder:** planned: Codex with GPT-6.3 Astra, High
- **Ran on:** not started
- **Package size:** 28 cards, 42 requirements, 2,391 words read first
- **State:** paused after the spec. The package is being corrected

## What happened

The package replaced a plan in which the builder would have read a task tracker, shared files and about ten context documents. Everything it needs is now in one private repository.

## What the package got right

The builder could work from the repository alone. Its plan was still wrong, because the package was.

## What was missing, wrong or in the way

**The big one, found after the first run:** the owner asked for a complete desktop assistant. The package described a small job runner. The preparer had added exclusions, approval steps, a pause and a "pick two jobs" gate that the owner never asked for, and the builder planned to them faithfully. The cold read missed it, because it compares the files with each other, not with what the owner said. The kit now asks for the owner's words behind every limit and has no pause unless they want one.

About 20 smaller things were fixed before launch. One fresh agent's cold read and our own checks found them. These five changed the kit:

| What | Cause | Change to the kit |
|---|---|---|
| Two files disagreed about what needs permission | Written at different times | The cold read looks for contradictions first |
| Some Fixed cards had a test that only one design could pass | A method written as a result | The playbook has a test for this |
| Earlier code in the reference folder could freeze other programs if run | Nobody had looked at it as a newcomer would | `GUIDE.md` has a "Rule" column for anything already built. The cold read looks for unsafe scripts |
| A private tracker was still named inside the copied code | Only the documents had been cleaned | The checker reads code files and Git history too |
| Where to run it was left open, and the first suggestion was a Linux cloud machine for a Windows app | The launch wasn't part of the package | `LAUNCH.md`, and a rule: run the builder where the product can run |

## Numbers

Not measured. They come after the first run.
