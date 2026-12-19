# Cold read

Open a new session with no history. Give it only the package, and this:

> You are checking a package that an AI agent will build from. You have never seen this project. Read only this repository. Change nothing.
>
> Start the way the builder would: `AGENTS.md`, `BRIEF.md`, `GUIDE.md`, `STATUS.md`. Then read every card and the requirements.
>
> First, in three lines: what is being built, how it will be known to be finished, and what the builder does first.
>
> Then list what you find, most harmful first. For each: the file, the words, why it matters, and a suggested fix. Look for:
> 1. Two places that disagree.
> 2. A Fixed result that is really a method, or whose test only one design could pass.
> 3. An order with no reason, or a claim with no source. "Tried" where the evidence only shows "read".
> 4. Something you would have to guess, ask or look for outside this repository.
> 5. Anything that could cause harm if followed literally, including scripts that are unsafe to run.
> 6. Words used without being explained, or one thing with two names.
> 7. Private details: names, links, paths, account details.
> 8. An ask in `requirements.csv` whose home doesn't really cover it.
> 9. Every limit: each "not", "only", "first ask", pause, exclusion or smaller first version. List those with no owner's words beside them.
> 10. Anything you could delete without losing something the builder needs.
>
> Say which files you did not read. If an area is clean, say so in one line. Don't invent findings to fill the list.

Check each finding yourself before you change anything. A fresh reader can be wrong too.
