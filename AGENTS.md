# AGENTS.md

## Purpose

- Maintain shared development environment configuration for `law-*` machines.
- Scope is dotfiles and helper scripts.

## Repo Layout

| Area | Files |
| --- | --- |
| Zsh | `configs/.zshrc`: entrypoint; `configs/zsh/common.zsh`: shared settings; `linux.zsh` and `macos.zsh`: OS overrides |
| Git and GPG | `configs/.gitconfig`: Git template with required placeholders; `configs/gpg/*`: GPG defaults |
| Shell history | `scripts/sanitize-shell-hist`: in-place cleanup with a backup |
| Setup | `README.md`: overview; `docs/setup-linux.md` and `docs/setup-macos.md`: OS-specific instructions |

## Scripts

- `scripts/sanitize-shell-hist <history_file>`
- Example: `scripts/sanitize-shell-hist ~/.zsh_history`
- Behavior: normalizes history entries, removes sensitive/failed commands, drops empty lines, deduplicates, and writes a timestamped backup (`<history_file>.bak.<epoch>`).
- Safety: edits in place; always verify the generated backup before deleting old history files.

## Important Development Notes

- Before planning or editing, read this guide and each child `AGENTS.md` on the path to the affected files. Add a child guide only for rules specific to that directory.
- `main` is the single canonical branch.
- Keep OS-specific behavior in `docs/setup-linux.md`, `docs/setup-macos.md`, `configs/zsh/linux.zsh`, and `configs/zsh/macos.zsh`.
- `configs/.gitconfig` must be personalized before use (`<INSERT ...>` fields for identity, key, token).
- `configs/.zshrc` and `configs/zsh/*` assume external tools exist (Oh-My-Zsh, znap, uv, nvm, Go, Docker-related binaries).
- Keep shell/script changes portable for Linux and macOS (`scripts/sanitize-shell-hist` branches by `$OSTYPE`).
- `.zshrc.zwc` is a compiled artifact; update it only when intentionally recompiling.
- Do not commit secrets, personal tokens, or host-specific credentials.
- Preserve the repository's MIT license.

## Quick validation

- Shell syntax check: `bash -n scripts/sanitize-shell-hist`
- Optional smoke test: run script against a temp copy of a history file, not your only live history file.
- Run the [contribution checks](docs/CONTRIBUTING.md#validation), including shell syntax checks and helper tests.

## Documentation style

- Put any prose introduction at the top of its section and limit it to 2–3 sentences. Prefer bullets for steps or facts, tables for comparisons, and Mermaid for flows or relationships.
- Keep commands, test cases, and examples intact. Remove repetition, preserve useful detail, and use consistent, descriptive headings.

## PR validation

- Watch CI on the latest PR commit and fix root causes until green. Retry only likely transient failures, with a reasonable limit. Reduce runtime and flakiness without dropping meaningful behavioral coverage. Do not skip or weaken checks.
- Run Codex Code Review on the latest commit. Fix valid P0/P1 findings and rerun review until none remain. For an invalid finding, reply with the evidence and rationale, then resolve the thread.
- After authorization to merge, use a signed squash commit on `main`. PR commits may be unsigned; verify the squash signature and post-merge CI.
