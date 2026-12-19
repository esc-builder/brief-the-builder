# Reading text from a scan

- **Kind:** tool
- **Freedom:** Open
- **Parts:** reading
- **Open it when:** choosing the text reader, before anything else is built
- **Checked:** 2026-12-18
- **Evidence:** vendor's own page

## What we want

Text good enough to find a date and a total, from a phone photo of a crumpled receipt.

## Why

Everything else depends on it. If this doesn't work, the project should stop early.

## What we know

- [Tesseract](https://github.com/tesseract-ocr/tesseract) is a free text reader that runs on your own computer, under the Apache 2.0 licence. Its makers say results depend a lot on the quality of the image.
- We haven't run it, or anything else, on receipts.

## What you are free to change

Use it, use another, or use two and compare.

## How we would know it works

Twenty made-up receipts, some creased or at an angle. Count right, wrong and unsure.

## Not known

How good it is on the owner's scanner. That needs a test with them.
