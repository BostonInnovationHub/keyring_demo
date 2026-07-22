try:
    # Preferred: python -m app.main
    from secure_store.manager import require_secret
except ModuleNotFoundError:
    # Also support: python app/main.py
    import sys
    from pathlib import Path

    repo_root = Path(__file__).resolve().parent.parent
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))

    from secure_store.manager import require_secret

def run():
    username = require_secret("username")
    password = require_secret("password")

    print("Running app with secure credentials...")
    print(f"Username: {username}")
    print(f"Password length: {len(password)} characters")

if __name__ == "__main__":
    run()
