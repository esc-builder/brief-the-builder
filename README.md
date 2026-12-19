# Brief the Builder

A playbook and template for handing a whole build to an AI coding agent. You put what you want, what you know and how you'll judge the result into one repository. The agent writes its own spec and builds from that repository alone.

**Use it when** you want one strong agent to take a project from idea to working product, and the hard part is telling it everything that matters without telling it how to do its job.

**Use something else when** the job is small (just ask), or when a team wants to agree on each feature before it is built. [GitHub Spec Kit](https://github.com/github/spec-kit) and [OpenSpec](https://github.com/Fission-AI/OpenSpec) are made for that. [How they compare](docs/compared.md).

## The idea in five lines

1. **The goal comes first**, with checks that show when it is done.
2. **One idea per card.** The agent opens a card when it reaches that part, so it doesn't read everything at once.
3. **Every card says how free the agent is:** Fixed, Preferred, Open, or Look, don't copy. Only results are ever fixed, never methods.
4. **The agent owns the spec and the stages.** It stops once so you can look, then builds in stages that each work.
5. **Every build is asked to report back** on how well its package worked, so the kit can improve.

## Start

**With an AI agent.** Give it this repository and say:

> Read AGENTS.md. I want to brief a builder for this: (your idea).

It asks what it needs, fills in a package and checks it. You approve the fixed points.

**By hand.** You need [Python](https://www.python.org/downloads/) 3.10 or newer, and Git. No Git? Use the green **Code** button and **Download ZIP**.

```bash
git clone https://github.com/esc-builder/brief-the-builder
cd brief-the-builder
python3 tools/new_package.py ../my-project --name "My Project"
```

Then follow [PLAYBOOK.md](PLAYBOOK.md). On Windows, type `py` instead of `python3`.

The package is only what's in `template/`, so don't fork this whole repository for your project.

## What is here

| Path | What it is |
|---|---|
| [PLAYBOOK.md](PLAYBOOK.md) | The method, step by step |
| [template/](template/) | The blank package you copy |
| [example/](example/) | A small package, filled in, for a made-up project |
| [prompts/](prompts/) | Ready text for the two jobs that need a fresh agent |
| [skills/](skills/brief-the-builder/SKILL.md) | The kit as a skill, for agents that support them: copy the folder into your agent's skills folder |
| [docs/](docs/) | Why it works this way, what it is compared with, where to run a build |
| [builds/](builds/) | What each real build taught us |
| [AGENTS.md](AGENTS.md) | For agents: using this kit, or looking after it |

## How proven is it?

Early. The kit comes from preparing one real package, and checks by fresh readers caught real mistakes in both the package and the kit. **No build from a package has finished yet**, so nobody knows how well it works against other ways. [builds/](builds/) is updated as results come in, good or bad, and [docs/why.md](docs/why.md) includes the studies that point the other way.

## Licence

The template is free to use without credit (MIT No Attribution), and what you write in your copy is yours. Tools are MIT. The playbook and documents are CC BY 4.0. See [LICENSE.md](LICENSE.md).
