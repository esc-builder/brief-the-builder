# Adding or changing a card

One card per idea, about one screen. Copy `card-template.md` into `cards/` with a plain file name.

1. **Look first.** If a card covers it, improve that card.
2. **Write the need before the tool.** A need and a product are two cards.
3. **Give the reason and a real example.** If nothing has gone wrong yet, say so.
4. **Say how you know, and link it.** Never write "tried" for something you only read.
5. **Pick the freedom word.** A new or changed Fixed card needs the owner's yes to its exact result. Put the date in `Owner agreed`. Until then write `waiting`: the builder treats it as Fixed, and the check won't pass.
6. **Mark what you assumed.** If you answered for the owner, the evidence is `guess`, and the card says so.
7. **Keep out** tracker numbers, private links, names, secrets and the owner's private details.
8. **Replace, don't pile up.** Git keeps the history.

| Freedom | Use it only when |
|---|---|
| Fixed | The owner said so, in their own words. Your own worry about safety, data or money goes in as a suggestion until they agree. Only the result is fixed, never the method |
| Preferred | We tried one way, have strong evidence for it, or the owner likes it this way, and a better way may exist |
| Open | We have a maker's claim, a guess or nothing. Use this when unsure |
| Look, don't copy | We like the result, but the licence or terms forbid using it |

Two cards disagree? Name the conflict in both and ask the owner.

Then run `python3 tools/check_package.py --index`. It checks the shape and links and rebuilds `INDEX.md`.
