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
