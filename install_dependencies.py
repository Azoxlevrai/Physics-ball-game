"""Install the external dependencies used by main.py."""

import subprocess
import sys

# Third-party packages imported by main.py:
# - pygame (import pygame, import pygame.midi)
# - pretty_midi (import pretty_midi)
DEPENDENCIES = [
    "pygame",
    "pretty_midi",
]


def install(package: str) -> None:
    print(f"Installing {package}...")
    result = subprocess.run(
        [sys.executable, "-m", "pip", "install", package],
    )
    if result.returncode == 0:
        print(f"{package} installed successfully.")
    else:
        print(f"Failed to install {package}. Try manually: pip install {package}")
        sys.exit(result.returncode)


def main() -> None:
    print("Installing dependencies for Ball_Game...")
    for package in DEPENDENCIES:
        install(package)
    print("\nAll dependencies installed. You can now run: python main.py")


if __name__ == "__main__":
    main()
