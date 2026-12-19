# Starting the build

For the owner. The builder doesn't need this page.

| Choice | Ours | Why |
|---|---|---|
| Machine | [[fill: where the builder runs]] | [[fill: it can build, run and see the product there]] |
| App and model | [[fill: for example Codex or Claude Code, and the model]] | [[fill: reason]] |
| Effort | [[fill: the setting to start with]] | [[fill: reason, and when to lower it]] |
| Permission | [[fill: the setting that keeps it inside this folder and asks before going further]] | [[fill: what it may do without asking]] |
| Where the product will live | [[fill: whose computer or account, and who looks after it later; or "on the owner's computer"]] | [[fill: what it costs, and whose details it holds]] |

**Before you start**
- [ ] The owner has said yes to the brief and to every Fixed card.
- [ ] A fresh agent has read the package cold, and its findings are fixed.
- [ ] `python3 tools/check_package.py` shows no problems.
- [ ] The package is in a private repository of its own.
- [ ] The builder's tools are on the machine: [[fill: list them]]
- [ ] The builder can open the repository and save its work to it.
- [ ] `STATUS.md` says `**Stage:** not started. The package is ready for the first run.`

**First message:** `Read AGENTS.md and start.`

**What happens:** it writes `SPEC.md` and `STAGES.md`, then builds. You can read both at any time. If something you asked for is missing or smaller than you meant, say so.

**To stop it:** press stop in the app. At each stage end, the main version (`main`) is complete and works.

**To carry on later, in a new chat:** `Read AGENTS.md and STATUS.md, then continue.`
