"""Verify that the local Python environment meets PHY1003 course requirements."""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

REQUIRED_PACKAGES = ["numpy", "matplotlib", "scipy", "pandas", "jupyter", "pytest"]


def main() -> int:
    print(f"Python version: {sys.version.split()[0]}")
    if sys.version_info < (3, 10):
        print("[WARN] Python 3.10 or newer is recommended.")

    missing: list[str] = []
    for pkg in REQUIRED_PACKAGES:
        try:
            mod = importlib.import_module(pkg)
            ver = getattr(mod, "__version__", "installed")
            print(f"[OK] {pkg:<12} ({ver})")
        except ImportError:
            print(f"[MISSING] {pkg}")
            missing.append(pkg)

    repo_root = Path(__file__).resolve().parent.parent
    for folder in ("src", "data", "Module1_Basic_Data_Operations", "Final_Project"):
        status = "[OK]" if (repo_root / folder).is_dir() else "[MISSING]"
        print(f"{status} folder: {folder}")

    if missing:
        print("\nInstall missing packages with: pip install -r requirements.txt")
        return 1

    print("\nENVIRONMENT READY FOR PHY1003")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
