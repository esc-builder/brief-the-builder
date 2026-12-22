# Completeness audit

Give a fresh agent the original request, the benchmark list and the package, with this instruction. The request stays outside the package.

> Audit this build package against the request. Assume the builder will implement exactly what the package says. Change nothing.
>
> 1. **Target.** From the current request and applicable confirmed decisions, state the outcome, extent of work, deliverable and actual parity targets. Distinguish references, examples and historical decisions. Then state what the package would produce; list both material additions and omissions, and unresolved choices. Do not resolve material ambiguity by assuming larger or smaller scope.
> 2. **Parity.** For each benchmark, list its capabilities from its own source or documentation. Report those with no row in `requirements.csv`.
> 3. **Authority and scope.** List every material constraint, exclusion, gate, stop, staged scope, default, added mandatory capability or grant. For each: cite an explicit applicable owner decision or external rule, or mark `unsupported` / `unresolved`. Separate preparer proposals, product outcomes, action permissions and historical guidance; record whether linked startup instructions agree.
> 4. **Acceptance.** Report checks that could pass while the product fails the request, that only one design could pass, or that need no working deliverable.
> 5. **Facts.** Report claims under a `must` requirement whose basis is `reported` or `assumed`, and test or look up those you can.
> 6. **Contradictions.** Report any two places the builder can't both satisfy.
> 7. **Noise.** List text the builder doesn't need: narrative, quotes, explanation of ordinary practice, repetition.
>
> Output a table ordered by damage to the product: location, defect, evidence, exact replacement text. Say what you did not examine.

# Progress audit

For a build under way. Give a fresh agent the package or build repository, the sources it was prepared from, and this instruction.

> Audit this build against its requirements at a pinned revision. Change nothing.
>
> 1. **Coverage.** For each requirement and each outcome in the sources: `evidenced` (a check passed at this revision), `stated` (present, no check), `absent`, or `replaced` (cite the decision). Count each.
> 2. **Backlog.** List requirements no open work item points at. Report the share of work items that came from review findings rather than requirements.
> 3. **Owner inputs.** Report whether any check runs on the owner's real inputs (accounts, data, lists), and which inputs were never requested.
> 4. **Drift.** Report entry files and plans that contradict the current requirements or each other, and checks marked done without evidence.
> 5. **Operation.** For a running system: from the repository alone, can a fresh agent reach it, read its state, release and roll back? Name what exists only outside the repository.
>
> Output the counts, then a table ordered by damage to the product: requirement, state, evidence, next action. Say what you did not examine.
