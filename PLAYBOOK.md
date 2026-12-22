# Preparing a build package

For the agent that turns a request into a package. Input: an owner's request and any material they point to. Output: a repository from which a separate, highly capable agent builds the whole product with no other context.

The builder is assumed to be better than you at design, decomposition and code. The package supplies only what it cannot derive: the target, the parity bar, verified external facts, the environment, its authority, and how completion is judged.

## Writing rules

- Specify the current product and assignment, not the conversation. Keep private source quotes and decision history in the preparer's authorized record; pass only the necessary verified outcomes, permissions, unresolved choices and source provenance. No biography, mood, stories or persuasion.
- State behaviour as testable fact: actor, condition, result. Give numbers where they exist.
- One fact in one place. Link, don't repeat.
- Specify outcomes. Name a method only where it is an external requirement, such as a protocol or platform.
- Leave out anything the builder knows or can look up faster than it can read.

## 1. Fix the target

1. Derive the current objective, deliverable, runtime and extent of work from the request: investigation, design, implementation or a combination. Where plausible readings materially change the outcome, confirm with the owner before binding either. Examples are not automatically scope limitations or requirements. Use this full-product kit only when that is the assignment; a bounded investigation or design does not become a full build just because this template exists.
2. Treat a named product as a parity target only when the current request establishes that role. Distinguish parity targets, reusable code and research references. Enumerate the agreed parity scope; do not silently import or remove capabilities.
3. Verify facts and prior decisions against their current applicability. Ask about unresolved choices that materially change scope, deliverable, acceptance or permission; present recommendations as recommendations. No answer is not approval: continue unaffected authorized work, and leave the affected choice open. The builder owns routine engineering choices within the agreed scope.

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
| `origin` | `owner` (an explicit current requirement or confirmed applicable decision), `external` (an applicable law, platform, licence or protocol), `preparer` (your judgement or unconfirmed interpretation) |
| `benchmark` | Products that have it, separated by `;`, or `-` |
| `start_from` | Best code or design to begin with, or `-` |
| `acceptance` | Observation on the deliverable that settles it, and that a different design could also pass |

**Constraints reduce the product, so they carry the highest burden.** Include one only if the owner set it or an applicable external rule imposes it. Never add exclusions, approval gates, review stops, reduced first versions, staging orders, or safety limits on your own authority. A current action permission or restriction does not itself define product capability. Where benchmarks disagree, propose a setting or a design choice; do not make it mandatory without applicable authority. Keep genuine security and permission boundaries; record risks and unresolved choices in the report.

Cover failure behaviour as capabilities: interruption, restart, lost connection, concurrent use, stale state, partial completion, upgrade and removal.

## 4. Record facts

`facts.csv` holds what the builder can't cheaply find out: platform limits, API and licence terms, what an account or plan permits, measured performance, known defects, results of your own probes.

- `basis`: `tested` (you ran it), `read` (primary source), `reported` (someone else's claim), `assumed`.
- `consequence`: what it changes in the build. A fact with no consequence is deleted.
- Probe what could invalidate the product before handoff: authentication routes, plan entitlements, platform permissions, hardware. An `assumed` fact under a `must` requirement is unfinished work.

## 5. Define scenarios, environment and authority

- **Critical scenarios** cross several areas, include an interruption or fault, and state how the final state is read. Together they touch every area.
- **Environment** is inspected, not remembered: tools present and absent, versions, accounts, test resources.
- **Authority** lists actual applicable grants and exclusions in terms the builder can act on. Do not extend them from a previous project, a template, an approval of an AI-authored artifact or silence. Record the exact owner decision or applicable external source privately where appropriate; a missing material permission remains unresolved.

## 6. Assemble

```bash
python3 tools/new_package.py ../product --name "Product"
```

Fill every `[[fill: ...]]`. Put source material in `reference/`. The result stands alone: no links to private chats, trackers or documents.

## 7. Verify

1. `python3 tools/check_package.py` reports no problems.
2. **Completeness audit.** Give a fresh agent the original request, the list of benchmarks and the package, with [audit.md](audit.md). Most serious package failures are invisible from inside the package, because its files agree with each other about the wrong product. Resolve every finding.
3. **Cold start.** Give a second fresh agent only the package. Ask for its understood current outcome, architecture, first integration risk, build sequence and unresolved choices. Legitimate material ambiguity or missing permission is a reason to clarify, not a package defect to be filled by guessing. Compare the understood outcome with the agreed scope, whether larger or smaller.
4. Report to the owner in under a page: what will be built, benchmarks covered, anything infeasible with evidence, assumptions left, authority the builder still lacks.

## 8. Launch and continue

- Run the builder where it can execute the deliverable: a Windows application on Windows, an iOS application on a Mac. Elsewhere, checks stay `not run`.
- Use the strongest model available. Set `STATUS.md` to `State: ready`. First message: `Read AGENTS.md and build.`
- To continue in a new session: `Read AGENTS.md and STATUS.md and continue.`
- Corrections go into the current package, not only into chat. When the target changes, reconcile `BRIEF.md`, `requirements.csv`, `STATUS.md`, and any plan or startup pointer; mark older plans as historical rather than silently carrying them into the new target. Identify the governing revision. Delivery is not evidence of the receiver's use or the product's acceptance.
- Work items come from requirements without evidence. A review finding becomes a work item when it names the requirement it protects.
- Ask the owner once, as one list, for every input the build depends on (accounts, lists, data rights), before the dependent work.
- Run acceptance checks in CI or a second agent's session as well. A builder's own report is `reported`.
- A product that keeps running documents its operation in the repository: what runs where, how to reach it, release, roll back and restore, and the names of everything kept outside the repository. Run the progress audit in [audit.md](audit.md) before a change of builder.
- Before publishing the repository: `python3 tools/check_package.py --history`.
