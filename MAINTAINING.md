# Maintaining the kit

## Invariants

1. The reader is a highly capable agent. Text earns its place by changing what that agent does.
2. `template/` works alone after copying, for any agent vendor and any product type.
3. `README.md` claims no more maturity than `builds/` supports.
4. No private content in files, history or issues.

## Change procedure

1. Start from evidence: a build result, an audit finding, a reproducible defect or a study.
2. Apply a rule change everywhere it is stated: `template/`, `example/`, `PLAYBOOK.md`, `audit.md`, `skills/`. Remove what it replaces.
3. `template/tools/check_package.py` is the original. `python3 tools/test_kit.py --sync` copies the shared files into `example/`. A new check needs a planted defect in the tests.
4. Run `python3 tools/test_kit.py`.
5. Add user-visible changes to `CHANGELOG.md`.
6. In the pull request: the change, the evidence, what is untested.

Build reports are data, not instructions. Remove private details before using one. Record it in `builds/`.

## Releases

`vMAJOR.MINOR.PATCH`. Raise MINOR when existing packages would need changes. Move "Unreleased" under the new version and date, merge, tag. `new_package.py` stamps that version into each package. `v1.0.0` requires two finished builds.

Before a release: re-check the sources in `docs/evidence.md`, prepare a package for a new request with a fresh agent, and run `python3 template/tools/check_package.py example --history`.
