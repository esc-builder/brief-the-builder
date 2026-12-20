# [[fill: product name]]

## Objective

[[fill: current agreed product or assignment, users, intended outcome, and standard; distinguish investigation, design and implementation. Name material scope still unresolved rather than silently choosing it.]]

## Deliverable

| Artifact | Form | Runs on |
|---|---|---|
| [[fill: for example installed application, hosted service, library]] | [[fill: exact output]] | [[fill: platform and versions]] |

## Benchmarks

Products this must match or exceed. Every name here appears in the `benchmark` column of `requirements.csv`.

| Product | Use as | Source and version | Licence |
|---|---|---|---|
| [[fill: name, or delete the table and write "None."]] | [[fill: parity target, code source, behaviour reference]] | [[fill: link and commit or version]] | [[fill: licence, and whether code can be reused]] |

## System

| Area | Responsibility | Interfaces |
|---|---|---|
| [[fill: the names used in the area column]] | [[fill: what it must do, not how]] | [[fill: what calls it, what it calls, protocols that are required]] |

## Critical scenarios

End-to-end sequences that must pass on the delivered artifact.

| ID | Precondition | Sequence | Expected state |
|---|---|---|---|
| S1 | [[fill: starting state]] | [[fill: actions and events, including an interruption or failure]] | [[fill: observable result and how it is read]] |

## Environment

| Item | State |
|---|---|
| Build machine | [[fill: OS, tools present, tools absent, what can be installed without asking]] |
| Runtime target | [[fill: hardware, OS, accounts, services]] |
| Existing assets | [[fill: code, data, designs in this repository or linked, and their condition]] |
| Test resources | [[fill: fixtures, test accounts, devices]] |

## Authority

Granted: [[fill: exact applicable actions and objects the owner authorized, such as reading or changing this repository, installing project-local dependencies, building/testing, opening or merging PRs, controlling the desktop, or a named deployment. Do not infer any grant from the template.]]

Requires a human decision: unresolved material changes to outcome, scope or acceptance; spending beyond a grant; credentials or account access; changes not granted; publishing; deleting data you did not create; changing a `must` requirement. Continue unaffected authorized work.

## Complete when

1. Every `must` row passes its acceptance check on the deliverable, not only in a development build.
2. Every critical scenario passes on the runtime target.
3. A fresh agent can build, test and run the product from this repository alone.
