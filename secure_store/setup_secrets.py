from getpass import getpass

try:
    # Preferred: python -m secure_store.setup_secrets
    from secure_store.manager import set_secret
except ModuleNotFoundError:
    # Also support: python secure_store/setup_secrets.py
    import sys
    from pathlib import Path

    repo_root = Path(__file__).resolve().parent.parent
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))

    from secure_store.manager import set_secret


def setup() -> None:
    print("Configure secure credentials for myapp\n")

    username = input("Enter username: ").strip()
    password = getpass("Enter password: ").strip()

    if not username:
        raise ValueError("Username cannot be empty.")
    if not password:
        raise ValueError("Password cannot be empty.")

    set_secret("username", username)
    set_secret("password", password)

    print("\nCredentials stored securely in Windows Credential Manager.")


if __name__ == "__main__":
    setup()
