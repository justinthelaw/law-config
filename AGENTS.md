# AGENTS.md

Maintain shell, Git, and GPG configuration for `law-*` machines. Read the nearest nested `AGENTS.md` before editing; add one only for directory-specific rules.

| Area | Where to look |
| --- | --- |
| Shell startup | `configs/.zshrc`, `configs/zsh/` |
| Git and GPG | `configs/.gitconfig`, `configs/gpg/` |
| History helper | `scripts/sanitize-shell-hist`, `tests/` |
| Setup, checks, and reporting | [README](README.md), [Contributing](docs/CONTRIBUTING.md) |

## Constraints

- Keep OS-specific setup and shell behavior separate. Keep `env.zsh` usable without interactive prompts, plugins, or completion.
- Keep shell helpers portable across Linux and macOS. Test history edits on a temporary copy and verify the backup.
- Never commit tokens, machine-specific credentials, or personalized Git config. Regenerate `.zshrc.zwc` only when intentionally recompiling.

## Documentation style

- Keep introductions to 2–3 sentences. Prefer lists, tables, or diagrams to repeated prose.

## PR validation

- Use the [contribution checks](docs/CONTRIBUTING.md#validation). After every change, repeat required CI and Codex Code Review until CI is green and Codex explicitly completes with no unresolved findings on the exact current PR head. Silence and results from earlier commits do not count.
- Fix valid findings and true check failures at the root cause with focused commits. Preserve functionality and runtime performance; do not skip, weaken, or paper over a failure or add needless complexity. Retry only likely transient failures.
- Reply to mistaken or out-of-scope findings on the PR with evidence and rationale. Resolve the thread or document why no change is appropriate; never ignore a valid issue.
- After authorization, squash merge with a signed commit to `main`. Verify its signature and post-merge CI.
