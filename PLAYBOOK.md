# Playbook

How to turn an idea into a package that an AI agent can build from alone.

**Who does what**

| Who | Does |
|---|---|
| The owner | Says what they want, agrees the fixed points, accepts the result |
| The preparer (a person or an agent) | Collects, checks and writes the package. Doesn't design the product, shrink it or add limits to it |
| The builder (an agent) | Writes the spec and stages, then builds |

**Words used here.** A *repository* is a project folder that keeps its full history, usually on GitHub. `main` is its finished version. A *session* is one chat with an agent. A *card* is one short note about one idea.

The preparer and the builder should be different sessions. The builder starts with no history, which is the point: if it needs something that isn't in the repository, the package is missing it.

## 1. Check that this is the right tool

| The job | Do this |
|---|---|
| Takes one sitting | Ask the agent directly |
| One change to code that already exists | Write a short issue with a check |
| A team wants to agree on each feature | Use a spec tool ([comparison](docs/compared.md)) |
| A whole product, one strong agent, many choices open | Carry on |

## 2. Collect what the owner wants

Use their words. Ask about:

- What changes in their day when this exists? Ask for one story, start to finish.
- How complete is it? Is it a first version, or the whole thing? Which products should it match?
- What would make them stop using it?
- What must never happen?
- Is there anything they want left out? Nothing is a fine answer.
- What exists already: code, designs, accounts, machines?
- Where will it live, under whose account, and who looks after it later?
- Whose personal details will it hold or show? Could showing them put someone at risk?
- What can it cost, in money and in their time?

**Every limit needs the owner's words.** Keep the quote beside it. A limit is anything that tells the builder not to, only, first ask or stop. If they didn't say it, leave it out, or list it for them as a suggestion. Your own caution isn't a requirement. Their small examples aren't the size of the product.

If you can't reach the owner, write your best guess, mark its evidence `guess`, and ask before launch.

Write every ask as a line in `reference/requirements.csv`. Each line has a home: the card or file that covers it. An ask without a home gets lost.

## 3. Look before you card

Search for tools and projects that already do the job or part of it. Note the licence, the date and whether you read it or ran it. The builder decides whether to use them. You make sure it knows they exist.

## 4. Make the package

```bash
python3 tools/new_package.py ../my-project --name "My Project"
```

On Windows, type `py` instead of `python3`. Fill the files in this order. Every gap looks like `[[fill: ...]]`:

| File | The test for it |
|---|---|
| `knowledge/WORDS.md` | It names the parts, and nobody has to ask what a word means |
| `BRIEF.md` | A stranger can say what it is and how you'd know it's finished |
| `knowledge/cards/` | One idea each, about one screen, with a reason and how you know |
| `GUIDE.md` | Every Fixed result is listed. So is everything nobody has proved |
| `reference/requirements.csv` | Every ask has a home |
| `AGENTS.md`, `README.md` | Only the gaps. The rest is ready to use |
| `LAUNCH.md` | The owner knows what to press and what happens next |

Delete what doesn't apply, including whole sections. A small project may need six cards. Leave out what the builder can see for itself in the code or look up easily.

### How free is the builder?

Every card carries one word: Fixed, Preferred, Open, or Look, don't copy. [ADDING.md](template/knowledge/ADDING.md) says when to use each. Use Open when unsure.

Keep Fixed short. Each one takes a choice away from the builder for good. Read each Fixed card back to the owner in plain words and write the date of their yes on it. Until then it says `waiting`, and the check won't pass. The same goes for the brief.

**A good Fixed test could be passed by a different design.** "Pull the plug halfway; no original file is lost" is a result. "Uses a temp folder and an atomic rename" is a method in disguise.

## 5. Check it

1. Run `python3 tools/check_package.py --index` in the package. Fix every problem.
2. Put private names in a file called `.private-words`, one per line, and run it again. It finds common leaks, not all of them: it can't recognise a phone number or a street address.
3. **Cold read.** Give the package to a fresh agent with [prompts/cold-read.md](prompts/cold-read.md). It looks for contradictions, orders without reasons, methods dressed as results, and things a builder would have to guess. Expect real findings.
4. Fix them. If you changed a lot, do another cold read.
5. Read the owner's first message again beside the brief. Is anything smaller, missing or forbidden that they didn't ask for? Take it out.
6. Show the owner the brief, the Fixed list and every limit. Get a yes, and write in the dates.

## 6. Give it its own private repository

1. First, on GitHub, open Settings, then Emails, and switch on "Keep my email addresses private". Otherwise every saved change carries your address.
2. Make a **private** repository with the package in it. Without a command line: in [GitHub Desktop](https://desktop.github.com), add the folder, choose "create a repository", then Publish with "Keep this code private" ticked. With the GitHub CLI, inside the folder:

```bash
git init -b main
git add .
git commit -m "Add the build package"
gh repo create my-project --private --source . --push
```

## 7. Choose where it runs

**Run the builder where the product can run.** A Windows app needs Windows, a phone app needs its simulator, and a web service is happy on a Linux cloud machine. An agent that can't run its own work can only guess that it works. [More on this](docs/where-to-run.md), including permissions.

If the product goes online, decide who publishes it. Many website hosts publish every change to `main` by themselves. Switch that off, or make it a test address, until the owner says yes.

Pick the strongest model you can afford for the first run, because the spec shapes everything after it. Later stages are often fine on a lower setting.

## 8. Start

First message: `Read AGENTS.md and start.` Don't add a long prompt. If you feel you need one, something is missing from the package: put it there.

The builder writes `SPEC.md` and `STAGES.md`, then builds. If the owner asked to look first, put a pause in `AGENTS.md` before launch. Whenever you read its plan, check:

- Is this the thing you wanted?
- Is it the whole thing, or a smaller one?
- What is listed as "not planned", and are you fine with that?
- Did it change anything Preferred, and is the reason good?

If something is off, change the repository and tell it.

## 9. While it builds

- Answer questions by changing the repository, not only in chat. The next session won't see the chat.
- At each stage end, `main` is complete and works. Come back to that point if something goes wrong.
- Between stages, try what it made. Put what you notice in `STATUS.md` or a card.
- "Not run" is an honest answer. Treat a claim without evidence in `RESULTS.md` as not done.
- If the same thing goes wrong twice, fix the card that allowed it.

## 10. Finish and pass it on

- Go through "Done when" with the evidence beside it.
- The package becomes the project's own documents. Delete cards that are now plain in the code, and keep the reasons that aren't.
- Agree who looks after it now: updates, accounts, costs, and what to do when it breaks.
- Before making the repository public, run `python3 tools/check_package.py --history`. It searches old versions too, because deleting a file doesn't remove it from the history.
- Fill in "How well this package worked" in `RESULTS.md`, then follow [prompts/learn-back.md](prompts/learn-back.md). That is what improves the next one.

## When things go wrong

| You see | Usually means | Do this |
|---|---|---|
| The builder asks for something in another tool or chat | The package doesn't stand alone | Add it to the repository |
| It follows a card into a worse design | A method was marked Fixed, or a Preferred card had no reason | Rewrite the card as a result, with its reason |
| The plan is smaller than what was asked | The preparer added limits, or wrote a first check as if it were the goal | Compare it with the owner's own words and take the extras out |
| It reads for a long time before starting | Too much in the first four files | Move detail into cards. The checker warns above 3,000 words |
| It reports success, but the thing doesn't work | It couldn't run the product, or the check was too weak | Change the machine or write a check that can fail |
| It stops again after you said to build | It isn't sure what it may do alone | Point it at the "Stop and ask only for" list in its `AGENTS.md` |
| Two cards disagree | Both were written in good faith | Name the conflict in both, and ask the owner |
| Usage runs out halfway | Normal for a big build | Stop at a stage end. Start a new session with `Read AGENTS.md and STATUS.md, then continue.` |
