import re

from sqlalchemy import create_engine, text
from sqlalchemy.engine.url import make_url
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.core.config import settings


engine = create_engine(settings.DATABASE_URL)
SessionLocal = sessionmaker(autoflush=False, autocommit=False, bind=engine)

if engine:
    print(f"✅ connected is successfully.")
else:
    print(f"❌ connected is false.")

Base = declarative_base()


def ensure_database_exists() -> None:
    """Create target Postgres database when it doesn't exist yet."""
    db_url = make_url(settings.DATABASE_URL)
    target_db = db_url.database

    if not target_db:
        return

    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", target_db):
        raise RuntimeError(f"Unsupported database name: {target_db!r}")

    admin_engine = create_engine(db_url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    try:
        with admin_engine.connect() as conn:
            exists = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": target_db},
            ).scalar()
            if not exists:
                conn.execute(text(f'CREATE DATABASE "{target_db}"'))
    finally:
        admin_engine.dispose()


def ensure_default_roles(_db: Session | None = None) -> None:
    """Ensure baseline roles exist (registration defaults to role_id=1; RBAC uses role name admin).

    Uses a dedicated committed transaction on ``engine`` so rows are visible to every
    connection before ``Session`` ORM INSERTs (avoids SA2/Core-vs-ORM transaction quirks).

    Optional ``_db`` is ignored; kept so call sites can pass the request session unchanged.
    """
    with engine.begin() as conn:
        conn.execute(
            text(
                """
                INSERT INTO roles (id, name, description, status, created_at, updated_at)
                VALUES
                    (1, 'user', 'Default registered user', true, NOW(), NOW()),
                    (2, 'admin', 'System administrator', true, NOW(), NOW())
                ON CONFLICT (id) DO NOTHING
                """
            )
        )
        has_user_role = conn.execute(
            text("SELECT 1 FROM roles WHERE id = 1 LIMIT 1")
        ).fetchone()
        if has_user_role is None:
            raise RuntimeError(
                "Default roles were not seeded (missing id=1 in roles). "
                "Check DATABASE_URL points at this stack's Postgres (in Docker use host `db`, not host.docker.internal)."
            )


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()