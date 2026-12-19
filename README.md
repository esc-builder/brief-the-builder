# Brief the Builder

A build-package format and procedure for handing a complete product to an autonomous coding agent. One agent prepares the package, another builds from it with no other context.

## Use

Give an agent this repository and the request:

```
Read AGENTS.md. Prepare a build package for: <request, benchmarks, links, environment>
```

Then start the builder in the resulting repository:

```
Read AGENTS.md and build.
```

## Package

| File | Contains |
|---|---|
| `AGENTS.md` | Build contract: precedence, execution, completion, state |
| `BRIEF.md` | Objective, deliverable, benchmarks, system, critical scenarios, environment, authority |
| `requirements.csv` | Every behaviour, with strength, origin, benchmark, starting point and acceptance check |
| `facts.csv` | Verified facts the builder can't cheaply derive, with basis, source and consequence |
| `STATUS.md` | Position, next action, decisions, evidence per requirement |
| `reference/` | Source material |
| `tools/check_package.py` | Validation: structure, coverage, benchmark parity, unsupported constraints, links, leaks |

## Principles

1. The package states the target, the facts and how success is judged. The builder owns everything else.
2. Scope is the complete product. Benchmarks are tracked to individual requirements, so a dropped capability is visible.
3. Constraints come only from the owner or an external rule.
4. Every claim says whether it was tested, read, reported or assumed.
5. Completion is evidence on the delivered artifact.

## Repository

[PLAYBOOK.md](PLAYBOOK.md) procedure · [audit.md](audit.md) independent audit · [template/](template/) blank package · [example/](example/) filled package · [skills/](skills/brief-the-builder/SKILL.md) the kit as an agent skill · [docs/evidence.md](docs/evidence.md) support for the method · [builds/](builds/README.md) results

Requires Python 3.10 or newer. **Maturity:** no build from a package has finished yet. Suited to whole products; for a small change, ask the agent directly.

Licences: template MIT No Attribution, tools MIT, documents CC BY 4.0. [LICENSE.md](LICENSE.md)
