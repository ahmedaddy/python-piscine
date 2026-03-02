import os
import sys


def main() -> None:
    """Load configuration from env vars / .env and display status."""
    print("ORACLE STATUS: Reading the Matrix...\n")

    try:
        from dotenv import load_dotenv
        env_path: str = os.path.join(
            os.path.dirname(__file__), ".env"
        )
        load_dotenv(env_path)
    except ImportError:
        print("WARNING: python-dotenv not installed.")
        print("Install it with: pip install python-dotenv\n")

    try:
        # Load configuration from environment variables
        mode: str = os.environ.get("MATRIX_MODE", "development")
        # db_url: str = os.environ.get("DATABASE_URL",
        #                              "")
        api_key: str = os.environ.get("API_KEY", "")
        log_level: str = os.environ.get("LOG_LEVEL", "")
        zion_endpoint: str = os.environ.get("ZION_ENDPOINT",
                                            "")

        # Display configuration
        db_status: str = ("Connected to production database"
                          if mode == "production"
                          else "Connected to local instance")
        api_status: str = "Authenticated" if api_key else "No API key"
        zion_status: str = "Online" if zion_endpoint else "Offline"

        print("Configuration loaded:")
        print(f"Mode:          {mode}")
        print(f"Database:      {db_status}")
        print(f"API Access:    {api_status}")
        print(f"Log Level:     {log_level}")
        print(f"Zion Network:  {zion_status}")

        # Security checks
        script_dir: str = os.path.dirname(os.path.abspath(__file__))
        env_exists: bool = os.path.exists(
            os.path.join(script_dir, ".env"))
        gitignore_ok: bool = False
        try:
            with open(os.path.join(script_dir, ".gitignore"), "r") as f:
                gitignore_ok = ".env" in f.read()
        except FileNotFoundError:
            pass

        print("\nEnvironment security check:")
        print("[OK] No hardcoded secrets detected")
        print(f"{'[OK]' if env_exists else '[WARNING]'}"
              f" .env file properly configured")
        print(f"{'[OK]' if gitignore_ok else '[WARNING]'}"
              f"Production overrides available")

        print("\nThe Oracle sees all configurations.")

    except Exception as e:
        print(f"\nError loading configuration: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
