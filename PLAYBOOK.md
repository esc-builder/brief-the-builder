# Preparing a build package

For the agent that turns a request into a package. Input: an owner's request and any material they point to. Output: a repository from which a separate, highly capable agent builds the whole product with no other context.

The builder is assumed to be better than you at design, decomposition and code. The package supplies only what it cannot derive: the target, the parity bar, verified external facts, the environment, its authority, and how completion is judged.

## Writing rules

- Specify the product, not the conversation. No quotes, biography, mood, history of decisions, stories or persuasion.
- State behaviour as testable fact: actor, condition, result. Give numbers where they exist.
- One fact in one place. Link, don't repeat.
- Specify outcomes. Name a method only where it is an external requirement, such as a protocol or platform.
- Leave out anything the builder knows or can look up faster than it can read.

## 1. Fix the target

1. Derive the objective, deliverable and runtime from the request. Where it can be read as a smaller or a larger product, take the larger. Examples in a request are instances, not the scope.
2. Every product named or researched as something to match becomes a benchmark. "Like X, Y and Z" means the union of their capabilities, at the best implementation of each.
3. Look up everything that can be looked up. Ask the owner only about choices that change what the product is and that evidence can't settle. Ask all of them at once, each with a recommended answer. Continue with the recommendation if no answer comes.

## 2. Survey benchmarks and reusable code

For each benchmark and candidate component, work from the source, documentation and tool listings at a pinned version, not from a summary:

1. Enumerate its full capability set.
2. Record language, licence and reuse terms, integration surface (library, process, protocol), runtime needs, and known defects.
3. Identify which implementation of each capability is strongest, and why.

Build the capability union first. Then map each capability to the best starting point. Record what exists as reusable; whether to use it is the builder's decision.

## 3. Write requirements

`requirements.csv`, one row per verifiable behaviour:

| Column | Content |
|---|---|
| `area` | A name from the System table |
| `kind` | `capability` (does), `quality` (how well: speed, reliability, accessibility, security), `constraint` (must not, only) |
| `strength` | `must`, or `default` when the builder may substitute something better |
| `origin` | `owner` (the request requires or implies it), `external` (law, platform, licence, protocol), `preparer` (your judgement) |
| `benchmark` | Products that have it, separated by `;`, or `-` |
| `start_from` | Best code or design to begin with, or `-` |
| `acceptance` | Observation on the deliverable that settles it, and that a different design could also pass |

**Constraints reduce the product, so they carry the highest burden.** Include one only if the owner set it or an external rule imposes it. Never add exclusions, approval gates, review stops, reduced first versions, staging orders, or safety limits on your own authority. Where the benchmarks disagree on a behaviour, such as how often to ask for confirmation, require it as a user setting covering the range. Tell the owner about a risk in your report; don't encode it.

Cover failure behaviour as capabilities: interruption, restart, lost connection, concurrent use, stale state, partial completion, upgrade and removal.

## 4. Record facts

`facts.csv` holds what the builder can't cheaply find out: platform limits, API and licence terms, what an account or plan permits, measured performance, known defects, results of your own probes.

- `basis`: `tested` (you ran it), `read` (primary source), `reported` (someone else's claim), `assumed`.
- `consequence`: what it changes in the build. A fact with no consequence is deleted.
- Probe what could invalidate the product before handoff: authentication routes, plan entitlements, platform permissions, hardware. An `assumed` fact under a `must` requirement is unfinished work.

## 5. Define scenarios, environment and authority

- **Critical scenarios** cross several areas, include an interruption or fault, and state how the final state is read. Together they touch every area.
- **Environment** is inspected, not remembered: tools present and absent, versions, accounts, test resources.
- **Authority** grants as much as the owner has allowed, in terms the builder can act on. Anything left out becomes an interruption later.

## 6. Assemble

```bash
python3 tools/new_package.py ../product --name "Product"
```

Fill every `[[fill: ...]]`. Put source material in `reference/`. The result stands alone: no links to private chats, trackers or documents.

## 7. Verify

1. `python3 tools/check_package.py` reports no problems.
2. **Completeness audit.** Give a fresh agent the original request, the list of benchmarks and the package, with [audit.md](audit.md). Most serious package failures are invisible from inside the package, because its files agree with each other about the wrong product. Resolve every finding.
3. **Cold start.** Give a second fresh agent only the package. Ask for its architecture, first integration risk, build sequence and open questions. Every question is missing content. A plan smaller than the target is a defect in the package.
4. Report to the owner in under a page: what will be built, benchmarks covered, anything infeasible with evidence, assumptions left, authority the builder still lacks.

## 8. Launch and continue

- Run the builder where it can execute the deliverable: a Windows application on Windows, an iOS application on a Mac. Elsewhere, checks stay `not run`.
- Use the strongest model available. Set `STATUS.md` to `State: ready`. First message: `Read AGENTS.md and build.`
- To continue in a new session: `Read AGENTS.md and STATUS.md and continue.`
- Corrections go into the package, not only into chat. When the target changes, update `BRIEF.md`, `requirements.csv` and any plan the builder has written in the same commit, so no document describes the old product.
- Before publishing the repository: `python3 tools/check_package.py --history`.
