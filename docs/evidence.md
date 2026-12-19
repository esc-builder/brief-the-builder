# Evidence for the method

Sources opened 2026-12-18.

| Rule | Evidence | Strength |
|---|---|---|
| Keep always-read files minimal | Context files raised cost about 20% with no clear gain in completed tasks: [Gloaguen et al.](https://sri.inf.ethz.ch/publications/gloaguen2026agentsmd) | Moderate. Tested fixes in existing code, not new products |
| Remove unsupported constraints | The same study found agents follow instructions in these files. In [build 001](../builds/001-windows-desktop-app.md) the builder planned faithfully to constraints the request didn't contain, and produced a much smaller product | One study, one build |
| Audit against the request, not only within the package | Build 001 passed an internal consistency review while specifying the wrong product | One build |
| Require evidence or `not run` | Agents that missed hidden tests still reported success almost every time; an explicit verification step exposed far more gaps: [experiment](https://github.com/meabs/experiments/tree/main/2026-11-spec-driven) | Weak. One repository, one model |
| Builder owns design and sequence | Reasoned, not tested | None |

**Against:** in the same experiment, structured spec processes did no better than no process on hard bug reports, and worse than six lines of rules. [A 288-run study](https://arxiv.org/html/2607.27250v1) found failures came mostly from skill, not missing context. Don't use this kit for small tasks.

**Alternatives:** [GitHub Spec Kit](https://github.com/github/spec-kit) for feature-by-feature work with a reviewed spec, plan and tasks. [OpenSpec](https://github.com/Fission-AI/OpenSpec) for changes to a product that already exists.
