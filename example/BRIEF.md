# Receipt Namer

**Goal:** A command-line tool that renames scanned receipts so the owner can find them: date, shop and total in the file name. It works on a folder, on the owner's own computer, and never loses a scan. Today the owner renames about forty files by hand each month.

**Owner agreed to this brief:** 2026-12-18

**What it should feel like to use:** The owner scans a month of receipts into a folder and runs one command. A list appears: each old name beside the new one, with a question mark where the tool isn't sure. They fix two lines, say yes, and the files are renamed. A week later they notice a wrong date, run undo, and have the old names back.

**The parts and how they connect:** a sketch to show what is meant. Change it if you have a better one.

| Part | What it is for | State today | Must work without |
|---|---|---|---|
| reading | Finds date, shop and total in a scan | Not built | The internet |
| naming | Makes a safe file name from them | Not built | reading |
| renaming | Shows the plan, renames, undoes | Not built | reading |

**First test jobs, named by the owner:** rename a folder of five receipts; undo it.

**Left out, in the owner's words:** "I don't need a window or a web page, and it shouldn't do my expenses or send anything to the bookkeeper."

**Done when:**

| # | What must be true | How to prove it | Needs the owner? |
|---|---|---|---|
| 1 | The owner uses it for a real month of receipts and accepts it | They say so after using it | yes |
| 2 | On 20 made-up receipts, it gets the date and total right on at least 18, and marks the rest as unsure | A test that counts right, wrong and unsure. A wrong answer not marked unsure is a failure | no |
| 3 | Things that go wrong are handled: two receipts with the same name, a stop halfway, a file that isn't a receipt | A test for each. Nothing uncertain is reported as done | no |
| 4 | An agent that sees only this repository can say what it is, build it, test it and use it | Start one with no history and check its work | no |

**Your job:**
1. Read this and `GUIDE.md`.
2. Write `SPEC.md`: the design you chose and why, the interfaces, and a check for each part.
3. Write `STAGES.md`: your build order. Each stage is useful by itself, ends with everything working, and can be undone. Put something the owner can use early.
4. Build it stage by stage, to the end.

You own the spec and the stages. Don't shrink the goal to make a stage easier.
