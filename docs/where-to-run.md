# Where to run the builder

Product facts checked 2026-12-18. These apps change often, so check the linked page.

**The rule:** the builder should be able to build, start and look at the product on the machine it runs on.

| You are building | Good place | Why |
|---|---|---|
| A Windows desktop app | The app on a Windows PC, or a Windows virtual machine | Codex Cloud runs tasks in a [Linux container](https://github.com/openai/codex-universal), which can't run or show a Windows app |
| A Mac or iPhone app | A Mac | The build tools and simulator need one |
| A website, API, script or data job | A cloud agent or any computer | Linux does it all, and your computer can be off |
| Something with risky side effects | A separate machine or account | Mistakes stay there |

**Mixed is fine.** A cloud agent can write the spec and the shared code. Anything it can't run stays "not run" until a machine that can has tried it. GitHub's hosted Windows and Mac machines can build and test too, but they're slow to learn from compared with trying it directly.

## Permissions on your own computer

- **Keep the sandbox on.** A sandbox is a fence around the agent: it limits what its commands can reach. Codex on Windows has [its own](https://developers.openai.com/codex/windows/windows-sandbox).
- Give it **one folder**: the repository, and nothing else.
- Choose the setting that asks before going past those limits. In Codex that is [Ask for approval](https://learn.chatgpt.com/docs/agent-approvals-security). "Approve for me" hands many of those questions to a second AI. "Full access" removes the limits, so avoid it on a computer you care about.
- Other apps have the same choices under other names. Look for the setting that keeps the agent inside one folder and asks before going further.
- Expect questions about the network at first, when it fetches packages or pushes to GitHub.
- The computer must stay awake while it works.
