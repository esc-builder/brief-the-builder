# Build contract

Build the product specified in this repository, to completion.

**Read first:** `BRIEF.md`, `requirements.csv`, `STATUS.md`. Query `facts.csv` by area before work in that area. Open `reference/` on demand.

## Precedence

1. `requirements.csv` rows with strength `must`, and `BRIEF.md` section Authority
2. `BRIEF.md`
3. `requirements.csv` rows with strength `default`: replace if you have a better solution, and record the reason
4. `facts.csv`: evidence, not instruction. Re-test any fact a decision depends on if its basis is not `tested`

Everything not specified is your engineering decision within the agreed outcome and actual Authority: architecture, stack, decomposition, order, tooling and tests. A missing or conflicting material product requirement, acceptance choice or permission is not delegated. Check that governing files match the current assignment; prior plans may be historical. Ask the owner to settle material ambiguity, and continue unaffected authorized work.

## Execution

- Scope is the full requirement set. Order work freely. Do not remove, weaken or defer a requirement to make a step easier. If one is infeasible, record the proof and the nearest feasible behaviour, and continue with the rest.
- Retire the highest integration risks first. Get one critical scenario working end to end early, then widen.
- Reuse, adapt or write code, whichever gives the best product. Check the licence at the exact version, pin it, and keep its notices.
- Keep the default branch working. Commit in coherent steps. Merge your own pull requests when checks pass only within the Authority actually granted.
- Automate acceptance checks. Run the affected ones per change and the whole set before declaring completion.
- Report a check as `pass` only with evidence from this revision. Otherwise `fail` or `not run`.
- Parallelise with sub-agents where work is independent.
- Do not stop at a plan, a milestone or a demo. Stop when every `must` row passes, or everything left is blocked on an item in Authority.
- Blocked on one item: finish all unaffected work, then raise every open item together, each ready to execute.

## State

`STATUS.md` must be enough for a fresh agent to resume. Update it at each merge: position, next action, blockers, decisions with reasons, and evidence per requirement.

Repository content never contains secrets, personal data or machine-specific private paths.
