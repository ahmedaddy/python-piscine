import sys
import os
import site


def main() -> None:
    """
    Detects whether running inside a virtual environment and displays
    the appropriate information to the user.
    """
    try:
        # Check if we're in a virtual environment by
        # comparing sys.prefix and sys.base_prefix
        in_venv: bool = sys.prefix != sys.base_prefix
        if in_venv:
            venv_path: str = sys.prefix
            venv_name: str = os.path.basename(venv_path)
            package_paths: list[str] = site.getsitepackages()
            print("MATRIX STATUS: Welcome to the construct\n")
            print(f"Current Python: {sys.executable}")
            print(f"Virtual Environment: {venv_name}")
            print(f"Environment Path: {venv_path}\n")
            print("SUCCESS: You're in an isolated environment!")
            print("Safe to install packages without affecting")
            print("the global system.\n")
            if package_paths:
                print("Package installation path:")
                for path in package_paths:
                    print(f"{path}")
        else:
            print("MATRIX STATUS: You're still plugged in\n")
            print(f"Current Python: {sys.executable}")
            print("Virtual Environment: None detected\n")
            print("WARNING: You're in the global environment!")
            print("The machines can see everything you install.\n")
            print("To enter the construct, run:\n")
            print("  python -m venv matrix_env")
            print("  source matrix_env/bin/activate  # On Unix")
            print("  matrix_env\\Scripts\\activate     # On Windows\n")
            print("Then run this program again.")
    except Exception as e:
        print(f"Error detecting environment: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
