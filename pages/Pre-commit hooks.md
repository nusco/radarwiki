- **Blip:** [Pre-commit hooks](https://www.thoughtworks.com/radar/techniques/pre-commit-hooks)
- **Time:** ~50 minutes
- **Radar edition:** November 2025
- **Quadrant:** Techniques
- **Ring:** Adopt
- **Updated:** 2026-12-12
- **Status:** #undone

This plan assumes that you use Git.

---

## Current state (late 2026)

Git has had hooks, scripts that run at points like a commit or a push, since its early days, and frameworks like pre-commit (2014) made them easy to share across a team. Still, many teams rely only on CI to catch problems. In November 2025 the Radar put pre-commit hooks straight into Adopt, because coding agents commit more often and with less attention, which raises the risk of leaking a secret or committing obviously broken code. The advice is to keep hooks fast and focused on what's best caught before the commit, like secret scanning, and leave slower checks to CI. The blip isn't in the 2026 Radars.

## Level 1 — What they are (~20 min)

Explain how Git hooks work, and which checks belong in a pre-commit hook.

- [ ] **~5 min** · Read: [The Radar blip](https://www.thoughtworks.com/radar/techniques/pre-commit-hooks) (~1 min) — why hooks matter more with coding agents, and the advice to keep them minimal.
- [ ] **~15 min** · Read: [Git Hooks](https://git-scm.com/book/en/v2/Customizing-Git-Git-Hooks) (*Pro Git*, Scott Chacon and Ben Straub, ~7 min) — the client-side and server-side hooks, and where they live. Focus on the pre-commit hook.

## Level 2 — Set them up (~30 min)

Add a fast, shared pre-commit hook that scans for secrets.

- [ ] **~30 min** · **Do:** In a repository of yours, install the [pre-commit](https://pre-commit.com/) framework, and configure two hooks: a secret scanner such as [Gitleaks](https://github.com/gitleaks/gitleaks), and one fast check your team cares about, like a formatter. Commit a fake API key to a test branch, and check that the commit is blocked. Then time the hook on a normal commit. Done when it runs in a few seconds, and your coding agent's commits go through it too.

## Wrap-up

This plan covers it. Checks that run while the agent is still working, before it even commits, are covered in [[Feedback sensors for coding agents]].

## Review the blip

- [ ] **~5 min** · Re-read [Pre-commit hooks](https://www.thoughtworks.com/radar/techniques/pre-commit-hooks) now that you know the topic.

## Related blips

- **[[Gitleaks]]**: a secret scanner that's a common choice for a pre-commit hook.
- **[[Feedback sensors for coding agents]]**: the same idea, fast automated checks, applied during an agent's session rather than at commit time.
