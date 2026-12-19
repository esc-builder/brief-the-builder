# Starting the build

For the owner. The builder doesn't need this page.

| Choice | Ours | Why |
|---|---|---|
| Machine | A cloud agent | It's a command-line tool; Linux can build, run and test all of it |
| App and model | Any coding agent, with its strongest model for the first run | The spec shapes everything after it |
| Effort | High, then medium from stage 2 | The later stages are small |
| Permission | The usual cloud sandbox, with network only for packages | It needs nothing else |
| Where the product will live | On the owner's computer. They look after it | It costs nothing, and the receipts stay theirs |

**Before you start**
- [x] The owner has said yes to the brief and to every Fixed card.
- [x] A fresh agent has read the package cold, and its findings are fixed.
- [x] `python3 tools/check_package.py` shows no problems.
- [x] The package is in a private repository of its own.
- [x] The builder's tools are on the machine: Python or Node, and a free text reader for images
- [x] The builder can open the repository and save its work to it.
- [x] `STATUS.md` says `**Stage:** not started. The package is ready for the first run.`

**First message:** `Read AGENTS.md and start.`

**What happens:** it writes `SPEC.md` and `STAGES.md`, then stops once so you can look. Nothing else is built before that.

**At the pause, check:** Is it the thing you wanted? Does an early stage give you something to use? Is anything you asked for listed as "not planned"? Then say `Looks right. Build stage 1.` or say what to change.

**To stop it:** press stop in the app. At each stage end, the main version (`main`) is complete and works.

**To carry on later, in a new chat:** `Read AGENTS.md and STATUS.md, then continue.`
