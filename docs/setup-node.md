# Node.js setup

Use nvm for the current Node.js LTS release and its bundled npm. Install a different npm version only when a project requires it and supports your Node version.

```bash
export NVM_DIR="${XDG_CONFIG_HOME:-$HOME/.nvm}"
[[ -z "${XDG_CONFIG_HOME:-}" ]] || NVM_DIR="$XDG_CONFIG_HOME/nvm"
PROFILE=/dev/null bash -c 'curl -fsSL https://raw.githubusercontent.com/nvm-sh/nvm/v0.42.0/install.sh | bash'
[ -s "$NVM_DIR/nvm.sh" ] && . "$NVM_DIR/nvm.sh"
nvm install --lts
nvm alias default 'lts/*'
nvm use --lts
node -v
npm -v
```

Keep [nvm](https://github.com/nvm-sh/nvm)'s default HTTPS mirrors unless a trusted internal mirror is required.
