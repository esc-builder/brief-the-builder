# Compared with other ways

Checked 2026-12-18 by reading each project's own pages. We have not run a side-by-side test.

| | Who writes the spec | Best for | What you keep |
|---|---|---|---|
| **Just asking** | Nobody | Small jobs | The chat |
| **A short `AGENTS.md`** | Nobody | Working in a codebase that exists | One file of rules |
| **[GitHub Spec Kit](https://github.com/github/spec-kit)** (MIT) | The agent, step by step, with your review: spec, plan, tasks, code | Building features one at a time with a set process. Has many add-ons | A set of documents for each feature |
| **[OpenSpec](https://github.com/Fission-AI/OpenSpec)** (MIT) | The agent proposes and you agree before code | Changes to a product that keeps growing | Living specs and a record of changes |
| **Brief the Builder** | The builder, once, from your package | Handing over a whole product with many choices open | The goal, the reasons, the evidence, then the builder's own spec |

They can be combined. A builder may choose to run its stages with Spec Kit or OpenSpec. And once a product exists, a change-by-change tool is usually the better fit.
