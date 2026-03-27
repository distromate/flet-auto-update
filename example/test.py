from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read_text(relative_path: str) -> str:
    file_path = ROOT / relative_path
    if not file_path.exists():
        raise AssertionError(f"Expected file to exist: {relative_path}")
    return file_path.read_text(encoding="utf-8")


def main() -> None:
    pyproject = read_text("pyproject.toml")
    assert 'name = "distromate-flet-sample"' in pyproject
    assert 'version = "0.1.0"' in pyproject

    config = read_text("distromate.yaml")
    assert "plugin: flet" in config
    assert "fletArgs:" in config
    assert "appId: com.example.flet.sample" in config
    assert "publish:" not in config

    app = read_text("app.py")
    assert "import flet as ft" in app
    assert 'page.title = "DistroMate Flet Sample"' in app
    assert "ft.app(target=main)" in app

    requirements = read_text("requirements.txt")
    assert re.search(r"^flet\[cli\]==\d+\.\d+\.\d+$", requirements, re.MULTILINE)

    print("ok - flet sample")


if __name__ == "__main__":
    main()
