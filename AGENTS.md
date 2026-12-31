# AGENTS.md

Maintain shell, Git, and GPG configuration for `law-*` machines. Read the nearest nested `AGENTS.md` before editing; add one only for directory-specific rules.

Apply the [shared defaults](docs/setup-ai.md#set-my-defaults), including the code-first convention rule. Use the [workflow index](docs/setup-ai.md#find-a-workflow) to read only the sections needed for the assigned task.

## Repository map

| Area | Where to look |
| --- | --- |
| Shell startup | `configs/.zshrc`, `configs/zsh/` |
| Git and GPG | `configs/.gitconfig`, `configs/gpg/` |
| History helper | `scripts/sanitize-shell-hist`, `tests/` |
| Workstation setup | [Linux](docs/setup-linux.md), [macOS](docs/setup-macos.md) |

## Constraints

- Keep OS-specific setup and shell behavior separate. Keep `env.zsh` usable without interactive prompts, plugins, or completion.
- Keep shell helpers portable across Linux and macOS. Test history edits on a temporary copy and verify the backup.
- Never commit tokens, machine-specific credentials, or personalized Git config. Regenerate `.zshrc.zwc` only when intentionally recompiling.

## Documentation style

Follow the [shared documentation standards](docs/setup-ai.md#documents-and-slides).

## PR validation

- Read the [shared maintainer checks](docs/setup-ai.md#maintainer-checks) and run [local contribution checks](docs/CONTRIBUTING.md#validation).
- Require green CI and completed, clean Codex review on the exact PR head. Merge to `main` only with explicit approval by signed squash; verify signature and post-merge CI.
