---
name: brief-the-builder
description: Use when someone wants to hand a whole project to an AI coding agent, asks for a build brief, handoff package or spec package for a new product, or wants to check or improve such a package before launch. Not for small tasks or single features.
---

# Brief the Builder

Prepare a repository from which a highly capable agent can build a complete product with no other context.

1. Use the copy of `brief-the-builder` this skill sits in, or get `main` of https://github.com/esc-builder/brief-the-builder. If neither is available, say so; don't reconstruct it.
2. Follow its `PLAYBOOK.md` in full, including the audit and cold start.
3. Create the package outside the kit with `tools/new_package.py`.
4. Finish with the checker passing, audit findings resolved, and a report under one page. State any step that did not run.

Specify the complete product. Add no constraint the owner or an external rule didn't set. Launching, publishing and spending need separate authority.
