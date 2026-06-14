from app.core.config import Settings


def test_database_url_with_pgbouncer_param_is_sanitized():
    settings = Settings(
        _env_file=None,
        SECRET_KEY="test-secret",
        DATABASE_URL="postgresql://user:pass@host:5432/db?pgbouncer=true&sslmode=require",
    )
    assert settings.DATABASE_URL == "postgresql://user:pass@host:5432/db?sslmode=require"


def test_database_url_with_postgres_scheme_is_converted():
    settings = Settings(
        _env_file=None,
        SECRET_KEY="test-secret",
        DATABASE_URL="postgres://user:pass@host:5432/db",
    )
    assert settings.DATABASE_URL == "postgresql://user:pass@host:5432/db"
