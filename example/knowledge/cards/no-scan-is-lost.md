# No scan is ever lost or changed

- **Kind:** need
- **Freedom:** Fixed
- **Parts:** renaming
- **Open it when:** designing the rename and the undo
- **Checked:** 2026-12-18
- **Evidence:** owner's words, read
- **Owner agreed:** 2026-12-18

## What we want

Every scan that was in the folder is still there afterwards, with exactly the same contents. That holds when two receipts would get the same name, when the disk is full, and when the computer stops halfway. The owner can always get the old names back.

## Why

A scan may be the only copy, and the tax office can ask for it years later.

## What we know

- In Python, `os.replace` [silently overwrites](https://docs.python.org/3/library/os.html#os.replace) a file that already has the new name. A simple loop would lose a receipt when two shops and totals match.

## What you are free to change

How you do it: rename, copy, a log, a database, or something better.

## How we would know it works

Make a folder where two receipts get the same name. Stop the tool halfway. Count the files and compare their contents with the start. Then undo, and compare the names.

## Not known

Whether the owner's folder is synced to a cloud drive, which can make renames slow or repeat them. Make it safe either way.
