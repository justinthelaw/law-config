# Contributing

Branch from `main`; keep changes focused and Linux/macOS behavior separate. See [repository instructions](../AGENTS.md) for agent and PR requirements.

## Find the entry point

Use the [repository map](../AGENTS.md#repository-map) to find the shell startup, helpers, or setup docs. For a startup bug, reproduce from a clean temporary HOME in the mode that fails: interactive startup or the noninteractive environment. For a history bug, use a temporary history file.

Add the regression alongside the behavior it covers in [tests](../tests), then run the checks below.

## Validation

From the repository root, with [uv](https://docs.astral.sh/uv/getting-started/installation/) and Zsh installed:

```bash
uv tool install --upgrade --python 3.15 --with-requirements requirements-dev.txt pre-commit
uv tool update-shell
```

Open a new shell, then install the hooks once and run the same checks used in CI:

```bash
pre-commit install --hook-type pre-commit --hook-type pre-push
for file in configs/.zshrc configs/zsh/*.zsh; do zsh -n "$file" || exit $?; done
pre-commit run --all-files --hook-stage pre-commit
pre-commit run --all-files --hook-stage pre-push
```

The pre-push stage tests history backup and clean-HOME Zsh startup. Report which OS and checks you verified and any remaining manual setup gaps.

## Dependencies

- Dependabot groups Actions, pre-commit hooks, and Python validation tooling weekly.
- CI uses full Action commit SHAs and separate Node/npm pins. Review those runtime versions, the workstation nvm installer version, and Zsh plugin inputs when refreshing tooling.
- Keep workstations on Node LTS with bundled npm. An Actions runtime check does not test the workstation installer.

## Issues and pull requests

- Search [existing issues](https://github.com/justinthelaw/law-config/issues) before using the [issue templates](https://github.com/justinthelaw/law-config/issues/new/choose). For bugs, include your OS, exact commands, and redacted output.
- Follow [private reporting](SECURITY.md) for vulnerabilities. Do not include credentials or private shell history in issues or PRs.
- Summarize what changed and why, plus any Linux or macOS effects and test results.
