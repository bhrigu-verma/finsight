"""Tests for core modules — security, exceptions, config."""

import pytest

from app.core.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.core import (
    FinSightError,
    AuthenticationError,
    NSEDataError,
    NotFoundError,
    RateLimitError,
)


class TestPasswordHashing:
    """Test bcrypt password hashing."""

    def test_hash_password(self):
        hashed = hash_password("mypassword123")
        assert hashed != "mypassword123"
        assert len(hashed) > 20

    def test_verify_correct_password(self):
        hashed = hash_password("mypassword123")
        assert verify_password("mypassword123", hashed) is True

    def test_verify_wrong_password(self):
        hashed = hash_password("mypassword123")
        assert verify_password("wrongpassword", hashed) is False

    def test_different_hashes(self):
        hash1 = hash_password("same_password")
        hash2 = hash_password("same_password")
        # bcrypt generates different salts
        assert hash1 != hash2


class TestJWT:
    """Test JWT token creation and verification."""

    def test_create_access_token(self):
        token = create_access_token({"sub": "user123", "email": "test@test.com"})
        assert isinstance(token, str)
        assert len(token) > 10

    def test_decode_valid_token(self):
        token = create_access_token({"sub": "user123", "email": "test@test.com"})
        payload = decode_token(token)
        assert payload["sub"] == "user123"
        assert payload["email"] == "test@test.com"
        assert payload["type"] == "access"

    def test_refresh_token_type(self):
        token = create_refresh_token({"sub": "user123"})
        payload = decode_token(token)
        assert payload["type"] == "refresh"

    def test_decode_invalid_token(self):
        with pytest.raises(Exception):
            decode_token("invalid.token.here")


class TestExceptions:
    """Test custom exception hierarchy."""

    def test_finsight_error(self):
        err = FinSightError(message="test error", code="TEST_001")
        assert err.message == "test error"
        assert err.code == "TEST_001"
        assert err.status_code == 500

    def test_auth_error(self):
        err = AuthenticationError(message="bad credentials")
        assert isinstance(err, FinSightError)
        assert err.status_code == 401

    def test_nse_data_error(self):
        err = NSEDataError(
            message="NSE API failed",
            context={"symbol": "TCS"},
        )
        assert err.context["symbol"] == "TCS"
        assert err.status_code == 502

    def test_not_found_error(self):
        err = NotFoundError(message="Company not found")
        assert err.status_code == 404

    def test_rate_limit_error(self):
        err = RateLimitError(message="Too many requests")
        assert err.status_code == 429
