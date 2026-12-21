"""Smoke-test the real Zsh entrypoint with a clean, offline fixture."""

import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ZshStartupTests(unittest.TestCase):
    def test_noninteractive_env_loads_nvm_without_completion_or_duplicate_path(self):
        zsh = shutil.which("zsh")
        self.assertIsNotNone(zsh, "Install Zsh to run the startup smoke test")
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            nvm = home / ".nvm"
            nvm.mkdir()
            (nvm / "nvm.sh").write_text("export NVM_TEST_LOADED=1\n", encoding="utf-8")
            (nvm / "bash_completion").write_text(
                "export NVM_TEST_COMPLETION_LOADED=1\n", encoding="utf-8"
            )
            result = subprocess.run(
                [
                    zsh,
                    "-dfc",
                    """
                    source "$1/configs/zsh/env.zsh"
                    [[ $NVM_TEST_LOADED == 1 ]] || { print -u2 "nvm.sh not sourced"; exit 1; }
                    [[ -z $NVM_TEST_COMPLETION_LOADED ]] ||
                        { print -u2 "completion loaded in noninteractive shell"; exit 2; }
                    [[ $PATH == *":$1/scripts" ]] || { print -u2 "scripts missing from PATH"; exit 3; }
                    prior_path=$PATH
                    source "$1/configs/zsh/env.zsh"
                    [[ $PATH == "$prior_path" ]] || { print -u2 "PATH changed on reload"; exit 4; }
                    """,
                    "zsh-smoke",
                    str(ROOT),
                ],
                env={"HOME": str(home), "PATH": os.defpath, "ZDOTDIR": str(home)},
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
