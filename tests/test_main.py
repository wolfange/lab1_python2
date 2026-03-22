"""Smoke-тест точки входа."""

import os
import subprocess
import sys
from pathlib import Path

from lab1.main import main


def test_main_runs() -> None:
    main()


def test_main_module_as_script() -> None:
    """Запуск `python -m lab1.main` (блок if __name__ == \"__main__\")."""
    root = Path(__file__).resolve().parent.parent
    env = {**os.environ, "PYTHONPATH": str(root / "src")}
    r = subprocess.run(
        [sys.executable, "-m", "lab1.main"],
        cwd=root,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert r.returncode == 0
    assert "Платформа приёма задач" in r.stdout
