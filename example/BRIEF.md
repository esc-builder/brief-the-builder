# Clipstack

## Objective

A Windows clipboard manager that captures everything copied, finds and pastes any past item in under two seconds from the keyboard, and syncs between the owner's computers without a third-party service. It replaces Ditto, CopyQ and Windows clipboard history for daily use.

## Deliverable

| Artifact | Form | Runs on |
|---|---|---|
| Desktop application | Per-user installer and portable archive | Windows 11 x64 and ARM64 |
| Command-line client | `clipstack` executable, installed with the application | Same |

## Benchmarks

Products this must match or exceed. Every name here appears in the `benchmark` column of `requirements.csv`.

| Product | Use as | Source and version | Licence |
|---|---|---|---|
| [Ditto](https://github.com/sabrogden/Ditto) | Parity: capture, paste, groups, network sharing | `a80fd35` | GPL-3.0. Behaviour reference; code would set the product's licence |
| [CopyQ](https://github.com/hluk/CopyQ) | Parity: editing, tags, scripting, command line | `3d827a8` | GPL-3.0. Same |
| Windows clipboard history | Parity: instant access, pinning | Windows 11 | Closed |

## System

| Area | Responsibility | Interfaces |
|---|---|---|
| capture | Detect and store every clipboard change with its formats and source application | Win32 clipboard |
| store | Persist, index, deduplicate, expire, encrypt | Used by all areas |
| picker | Search, preview, edit and paste | Global hotkey, tray |
| automation | Commands and scripts over items | Command-line client |
| sync | Exchange items between paired computers | Encrypted peer connection on the local network |
| lifecycle | Install, update, migrate, remove | Windows installer conventions |

## Critical scenarios

End-to-end sequences that must pass on the delivered artifact.

| ID | Precondition | Sequence | Expected state |
|---|---|---|---|
| S1 | 50,000 stored items, text editor focused | Hotkey, type a fragment of a three-month-old item, Enter | Item pasted in the editor within 2 s of the hotkey; the previous clipboard content is restored |
| S2 | Two paired computers, the second asleep | Copy an image and formatted text on the first, kill its process during transfer, restart both | Both items present once on each computer, formats intact |
| S3 | Password manager marks its copy as excluded | Copy the password, then search for it on both computers and in the database file | No trace in any of them |

## Environment

| Item | State |
|---|---|
| Build machine | Windows 11 x64; Git, Python 3.12 and Visual Studio 2022 Build Tools present; project-local tools may be installed |
| Runtime target | The build machine, and a second Windows 11 computer on the same network |
| Existing assets | None |
| Test resources | Generated items only; a stub that copies with the exclusion formats |

## Authority

Granted: read and change this repository, install project-local dependencies, run builds and tests, open and merge pull requests.
Also granted: install and remove the application on both computers, and control the mouse and keyboard during tests.

Requires a human decision: spending beyond a grant; credentials or account access; changes outside this repository that are not granted; publishing; deleting data you did not create; changing a `must` requirement.

## Complete when

1. Every `must` row passes its acceptance check on the deliverable, not only in a development build.
2. Every critical scenario passes on the runtime target.
3. A fresh agent can build, test and run the product from this repository alone.
