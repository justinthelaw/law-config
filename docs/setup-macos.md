# macOS Setup

## Base packages

Install the shared tools with Homebrew.

```bash
brew install --cask brave-browser tailscale-app
brew install git gnupg go uv
```

- Tailscale docs: <https://tailscale.com/download/macos>
- Python (uv) docs: <https://docs.astral.sh/uv/getting-started/installation/>
- Go docs: <https://go.dev/doc/install>
- Node/NVM docs: <https://github.com/nvm-sh/nvm>

## Clone the repository

```bash
mkdir -p ~/Repos
git clone https://github.com/justinthelaw/law-config.git ~/Repos/law-config
cd ~/Repos/law-config
```

## Python via uv (preferred)

```bash
uv python install 3.15
uv python pin --global 3.15
```

- Use `uv venv` inside projects, not this configuration repository.

## Node.js via nvm

```bash
export NVM_DIR="${XDG_CONFIG_HOME:-$HOME/.nvm}"
[[ -z "${XDG_CONFIG_HOME:-}" ]] || NVM_DIR="$XDG_CONFIG_HOME/nvm"
PROFILE=/dev/null bash -c 'curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.42.0/install.sh | bash'
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
nvm install --lts
nvm alias default 'lts/*'
nvm use --lts
npm install --global npm@latest
node -v
npm -v
```

- Keep nvm's default HTTPS mirrors unless a trusted internal mirror is required.

## GPG configuration

```bash
mkdir -p ~/.gnupg
for file in configs/gpg/*.conf; do
  target="$HOME/.gnupg/$(basename "$file")"
  [[ -f "$target" ]] && cp "$target" "$target.bak.$(date +%s).$$"
  install -m 600 "$file" "$target"
done
chmod 700 ~/.gnupg
```

## Container and registry tooling

### Install Rancher Desktop

```bash
brew install --cask rancher
```

- Launch Rancher Desktop once and complete setup before using `docker`.

### Registry login

```bash
docker login ghcr.io
docker login
```

- Use a personal access token and keep a [Docker credential store](https://docs.docker.com/reference/cli/docker/login/) enabled.
