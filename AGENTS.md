# AGENTS.md

Maintain shell, Git, and GPG configuration for `law-*` machines. Read the nearest nested `AGENTS.md` before editing; add one only for directory-specific rules.

## Repository map

| Area | Where to look |
| --- | --- |
| Shell startup | `configs/.zshrc`, `configs/zsh/` |
| Git and GPG | `configs/.gitconfig`, `configs/gpg/` |
| History helper | `scripts/sanitize-shell-hist`, `tests/` |
| Workstation setup | [Linux](docs/setup-linux.md), [macOS](docs/setup-macos.md) |

## Constraints

- Apply the [coding-convention default](docs/setup-ai.md#set-my-defaults) when documentation and existing code disagree.
- Keep OS-specific setup and shell behavior separate. Keep `env.zsh` usable without interactive prompts, plugins, or completion.
- Keep shell helpers portable across Linux and macOS. Test history edits on a temporary copy and verify the backup.
- Never commit tokens, machine-specific credentials, or personalized Git config. Regenerate `.zshrc.zwc` only when intentionally recompiling.

## Documentation style

- Keep introductions to 2–3 sentences. Prefer lists, tables, or diagrams to repeated prose.

## PR validation

- Follow the [shared maintainer playbook](docs/setup-ai.md#fix-and-release-a-change) and [local contribution checks](docs/CONTRIBUTING.md#validation).
- A PR is ready only when required CI is green and Codex Code Review explicitly completes with no unresolved findings on the exact current PR head.
- Fix valid findings at the root cause without weakening checks. Address mistaken or out-of-scope findings on the PR with evidence and rationale, then record the disposition.
- Squash merge to `main` only with explicit approval and a signed commit. Verify its signature and post-merge CI.
