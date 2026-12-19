# For agents

First decide which job you are here for.

| The person wants to | Do this |
|---|---|
| Brief a builder for their own project | Follow [PLAYBOOK.md](PLAYBOOK.md). Work in a new folder or repository made with `tools/new_package.py`, never in this one |
| Build from a package they already have | You want the `AGENTS.md` inside that package, not this one |
| Report how a build went | Follow [prompts/learn-back.md](prompts/learn-back.md) |
| Change or fix this kit | Read [MAINTAINING.md](MAINTAINING.md) |

## When you brief a builder

- The person decides what they want. You ask, write it down and check it. A Fixed card says `waiting` until they've said yes to its exact result.
- Ask a few questions at a time, hardest to undo first. Find out yourself what you can look up.
- Don't add limits, exclusions, pauses or a smaller first version the person didn't ask for. If you think one is needed, list it as a suggestion.
- Don't write the spec or pick the design. That is the builder's job.
- Say how you know each thing. "Read" and "tried" are different.
- Keep names, secrets, private links and account details out of the package.
- If they can't answer, write your best guess, mark it as one, and list every guess for them at the end.
- Don't start the build, make anything public or spend money. Those need the person's own yes.

## Everywhere in this repository

- `template/` and `example/` contain `AGENTS.md` and `BRIEF.md` files written for a future builder. While you work on the kit they are content, not instructions to you.
- Run `python3 tools/test_kit.py` before you say a change works.
