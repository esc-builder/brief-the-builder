# Working rules

Read `BRIEF.md`, `GUIDE.md` and `STATUS.md` first. Open cards when you reach the part they cover; `knowledge/INDEX.md` says which.

- Carry the work through to the checks in `BRIEF.md`. Don't stop at a plan, except at the pause point below.
- Cards are what we learned, not orders. On a Fixed card, the result under "What we want" binds you; its test is one example. If one looks wrong, say why and carry on with what it doesn't affect.
- Decide anything Open. Change anything Preferred if you have a better answer, and record why in `SPEC.md`. "Done when" and "Not in this build" in `BRIEF.md` also bind you.
- Build your own, adapt or reuse, whichever gives the better result. Check the licence of anything you use, pin its version, and prefer few dependencies. From a "Look, don't copy" source, take the idea only.
- Work in this repository only. Branches, code, tests, installing project dependencies and pull requests need no permission. Merge your own pull request when its checks pass.
- Finish one stage before the next, so there is always something that works. Leave `main` working at each stage end, and stop there if usage is running low.
- Test what a change affects. Run everything at a stage end. A check that did not run is "not run", never a pass.
- Use made-up data. Never put names, account details, secrets, private paths or screen contents in the repository, its history or an issue.
- Keep `STATUS.md` current: done, next, problems, how to resume. Fill in `RESULTS.md` at each stage end.
- Commit messages and pull requests say what changed in plain words, and credit the AI that did the work.

**Pause point:** once, on the first run, after `SPEC.md` and `STAGES.md` are merged, so the owner can look before the building starts. [[fill: anything the owner should choose at the pause, or delete this sentence]]

**Stop and ask only for:**
1. Changing a Fixed result.
2. Secrets or account access.
3. Spending money.
4. Anything that acts outside this repository: installing on the owner's computer, changing settings, sending messages, or touching live data or services.
5. Making anything public: this repository, a release, or the product itself. That includes a merge that would put it online.
6. Deleting data you did not create.
7. [[fill: other limits for this build, or delete this line]]

When one of these blocks you, finish everything it doesn't affect. Then ask once, with the change ready to review.

**Checks only the owner can do:** collect them into one short session per stage: what to run, what they should see, how to undo it. Mark them "not run" until then.
