# Completeness audit

Give a fresh agent the original request, the benchmark list and the package, with this instruction. The request stays outside the package.

> Audit this build package against the request. Assume the builder will implement exactly what the package says. Change nothing.
>
> 1. **Target.** From the request alone, state the product, its deliverable and its benchmarks. Then state what the package would produce. List every difference.
> 2. **Parity.** For each benchmark, list its capabilities from its own source or documentation. Report those with no row in `requirements.csv`.
> 3. **Reductions.** List every constraint, exclusion, gate, stop, staged scope, default or "only / not / first / until" in any file. For each: the part of the request or the external rule that requires it, or `unsupported`.
> 4. **Acceptance.** Report checks that could pass while the product fails the request, that only one design could pass, or that need no working deliverable.
> 5. **Facts.** Report claims under a `must` requirement whose basis is `reported` or `assumed`, and test or look up those you can.
> 6. **Contradictions.** Report any two places the builder can't both satisfy.
> 7. **Noise.** List text the builder doesn't need: narrative, quotes, explanation of ordinary practice, repetition.
>
> Output a table ordered by damage to the product: location, defect, evidence, exact replacement text. Say what you did not examine.
