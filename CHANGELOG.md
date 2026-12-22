# Changelog

## Unreleased

- Progress audit for a build under way ([audit.md](audit.md)), four launch-and-continue lines in the playbook, and build record 002.

## v0.2.0 (2026-12-19)

Rebuilt as a specification for a highly capable agent. Packages from v0.1.0 need converting.

- Package reduced to `AGENTS.md`, `BRIEF.md`, `requirements.csv`, `facts.csv`, `STATUS.md` and `reference/`. Cards, guide, launch page, word list, stories and owner quotes removed.
- Benchmarks are tracked to requirement rows.
- Every requirement carries strength, origin, starting point and acceptance check. The checker rejects constraints that come from neither the owner nor an external rule.
- No built-in review stop or staged scope.
- New independent audit against the original request.

## v0.1.0 (2026-12-18)

First version: playbook, template, filled example, checker, copy tool, tests, prompts and the first build record. A fresh agent tried it on a made-up website before release, and its findings are fixed. No build has finished with it yet.
