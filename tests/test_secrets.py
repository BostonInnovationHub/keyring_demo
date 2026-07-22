from secure_store.manager import get_secret, set_secret

def test_round_trip():
    set_secret("test_key", "test_value")
    assert get_secret("test_key") == "test_value"
