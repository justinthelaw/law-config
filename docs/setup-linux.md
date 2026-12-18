# Linux Setup

## Base packages

Install core packages and virtualization tooling first.

```bash
sudo apt-get update
sudo apt-get -y install zsh curl git gnupg iproute2 isc-dhcp-client
sudo apt-get -y install build-essential libssl-dev zlib1g-dev \
  libbz2-dev libreadline-dev libsqlite3-dev \
  libncursesw5-dev xz-utils tk-dev libxml2-dev libxmlsec1-dev libffi-dev liblzma-dev
sudo apt-get -y install libvirt-daemon-system libvirt-clients qemu-kvm qemu-utils ovmf
```

### Optional desktop VM manager

Install `virt-manager` only if you need graphical VM management.

```bash
sudo apt-get -y install virt-manager
```

## Clone the repository

```bash
mkdir -p ~/Repos
git clone https://github.com/justinthelaw/law-config.git ~/Repos/law-config
cd ~/Repos/law-config
```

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

## Container, GPU, and network tooling

Set up the official package repositories before installing the packages.

| Tool | Repository setup |
| --- | --- |
| Docker Engine | [Ubuntu installation](https://docs.docker.com/engine/install/ubuntu/) |
| CUDA | [CUDA downloads](https://developer.nvidia.com/cuda-downloads) |
| NVIDIA Container Toolkit | [Installation guide](https://docs.nvidia.com/datacenter/cloud-native/container-toolkit/latest/install-guide.html) |
| Tailscale | [Linux installation](https://tailscale.com/download/linux) |

```bash
sudo apt-get -y install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
sudo apt-get -y install cuda
sudo apt-get -y install nvidia-container-toolkit
sudo nvidia-ctk runtime configure --runtime=docker
sudo systemctl restart docker
sudo apt-get -y install tailscale
sudo tailscale login
sudo tailscale up
```

## Developer tools

- Python (uv) docs: <https://docs.astral.sh/uv/getting-started/installation/>
- Go install docs: <https://go.dev/doc/install>
- Node/NVM docs: <https://github.com/nvm-sh/nvm>

## Python via uv (preferred)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### Configure Python

Open a new shell, then run:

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

## Registry login

```bash
docker login ghcr.io
docker login
```

- To use Docker without `sudo`, follow Docker's [post-install steps](https://docs.docker.com/engine/install/linux-postinstall/).
- On headless systems, use a personal access token and a [Docker credential store](https://docs.docker.com/reference/cli/docker/login/). Without a store, credentials are saved base64-encoded in `~/.docker/config.json`.
