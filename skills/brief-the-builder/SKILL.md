---
name: brief-the-builder
description: Use when someone wants to hand a whole project to an AI coding agent, asks for a build brief, handoff package or spec package for a new product, or wants to check or improve such a package before launch. Not for small tasks or single features.
---

# Brief the Builder

Prepares a repository that an AI agent can build a whole product from, with no other history.

1. **Find the kit.** If this skill sits inside a copy of `brief-the-builder`, use that copy. Otherwise get the latest release of https://github.com/esc-builder/brief-the-builder and say which version you got. If you can't download it, tell the person; don't rebuild it from memory.
2. **Read its `AGENTS.md`, then follow `PLAYBOOK.md`** from step 1. Step 1 may tell you this is the wrong tool. Believe it.
3. **Work in the person's own new folder or repository**, made with `tools/new_package.py`. Never in the kit.
4. **Finish with** the checker passing, a cold read done and its findings fixed, and the person's yes to the goal and to each Fixed card. Say plainly which of these didn't happen.

The person decides what they want and what is Fixed. The builder decides the design. You do neither: you ask, check and write it down. Starting the build, spending money and making anything public need the person's own yes.
