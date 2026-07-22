import keyring

SERVICE_NAME = "Keyring_Demo"


def get_secret(key: str) -> str | None:
    """Retrieve a secret from the OS credential store."""
    return keyring.get_password(SERVICE_NAME, key)


def set_secret(key: str, value: str) -> None:
    """Store a secret in the OS credential store."""
    keyring.set_password(SERVICE_NAME, key, value)


def require_secret(key: str) -> str:
    """Retrieve a secret or raise a clear error."""
    value = get_secret(key)
    if value is None:
        raise RuntimeError(
            f"Missing secret '{key}'. Run secure_store/setup_secrets.py to configure."
        )
    return value
