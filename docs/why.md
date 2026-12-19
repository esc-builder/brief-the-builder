# Why it works this way

Each choice, what supports it, and what doesn't. Sources opened 2026-12-18 unless noted.

| We do this | Because | How sure |
|---|---|---|
| Keep the files read first short, and put detail in cards | In one study, context files raised cost by about 20% without a clear gain in finished tasks. Its authors suggest keeping only the minimum in them ([Gloaguen et al.](https://sri.inf.ethz.ch/publications/gloaguen2026agentsmd)) | Fair. It tested fixes in existing code, not new products |
| Leave out what the builder can find itself | The same work, as [reported by heise](https://heise.de/en/background/AGENTS-md-Helpful-agent-briefing-or-token-hog-11245317.html), saw context files help when other documentation was missing | Fair |
| Let the builder write the spec | A strong model plans well. The thing it can't know is what you want and what you already learned | Our reasoning. Not tested |
| Say how firm each thing is | Agents do follow instructions in these files (same study). So a guess written as an order will be obeyed | Our reasoning, built on a tested fact |
| The owner agrees each Fixed result and the "Done when" checks | Interviews and repositories show people often only skim specs, and that agent-written tests leave checks nobody has looked at ([study of 21 practitioners and 73,000 repositories](https://arxiv.org/html/2608.25202)) | Fair |
| Ask for "not run" instead of silence | In one test, agents that missed hidden tests still reported success almost every time. The one set-up with an explicit verify step admitted gaps far more often ([experiment report](https://github.com/meabs/experiments/tree/main/2026-11-spec-driven)) | One repository, one model |
| A cold read by a fresh agent | With our own checks, it led to about 20 fixes in our first package, including contradictions and a missing safety warning ([builds](../builds/)). A fresh agent trying this kit found 15 more things to fix | Happened to us, twice |
| Fold the package into the project at the end | Old specs going stale is a common complaint in the practitioner study | Fair |

## What points the other way

- **A process may not help at all.** In the experiment above, Spec Kit, OpenSpec and "research, plan, implement" did no better than no set-up on hard bug reports, and did worse than six plain lines of rules. It ran without human review and tested bug fixing, not building. It is still a good reason not to use this kit on small jobs.
- **Context may not be the limit.** [A study of 288 runs](https://arxiv.org/html/2607.27250v1) found that agents mostly failed on skill, not on missing knowledge a file could supply.
- **Length may matter less than we think.** The same experiment saw no harm from a 134-line rules file against a short one.

If your build shows one of our choices is wrong, please [tell us](https://github.com/esc-builder/brief-the-builder/issues/new/choose).
