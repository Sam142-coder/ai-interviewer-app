from utils import auth_store


def test_create_and_authenticate_account(tmp_path, monkeypatch):
    monkeypatch.setattr(auth_store, "DB_PATH", tmp_path / "auth.db")

    success, message = auth_store.create_account("Test User", "Test@Example.com", "securepass123")
    assert success, message

    success, user, message = auth_store.authenticate("test@example.com", "securepass123")
    assert success, message
    assert user["name"] == "Test User"


def test_wrong_password_rejected(tmp_path, monkeypatch):
    monkeypatch.setattr(auth_store, "DB_PATH", tmp_path / "auth.db")

    auth_store.create_account("Test User", "test@example.com", "securepass123")
    success, user, message = auth_store.authenticate("test@example.com", "wrong-password")

    assert not success
    assert user is None
    assert message == "Incorrect email or password."


def test_duplicate_email_rejected(tmp_path, monkeypatch):
    monkeypatch.setattr(auth_store, "DB_PATH", tmp_path / "auth.db")

    auth_store.create_account("First User", "test@example.com", "securepass123")
    success, message = auth_store.create_account("Second User", "TEST@example.com", "anotherpass123")

    assert not success
    assert "already exists" in message
