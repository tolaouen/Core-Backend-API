import logging
import re
from typing import Optional

from sqlalchemy import create_engine, text
from sqlalchemy.engine.url import make_url
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app.core.config import settings

logger = logging.getLogger(__name__)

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

    # Avoid admin DB creation on managed/remote providers that do not expose the
    # default `postgres` database. This is intended for local/dev setups only.
    if db_url.host not in {"localhost", "127.0.0.1", "db"}:
        logger.info(
            "Skipping database creation for remote host %s; assuming target DB already exists.",
            db_url.host,
        )
        return

    admin_engine = create_engine(db_url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    try:
        with admin_engine.connect() as conn:
            exists = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :db_name"),
                {"db_name": target_db},
            ).scalar()
            if not exists:
                conn.execute(text(f'CREATE DATABASE "{target_db}"'))
    except OperationalError as exc:
        logger.warning(
            "Could not create database %s using admin connection: %s",
            target_db,
            exc,
        )
    finally:
        admin_engine.dispose()


def ensure_default_roles(_db: Optional[Session] = None) -> None:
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

        # Note: do not alter legacy full_name here to avoid heavy ACCESS EXCLUSIVE
        # locks during startup. Apply that as a one-time manual SQL patch instead.
        has_user_role = conn.execute(
            text("SELECT 1 FROM roles WHERE id = 1 LIMIT 1")
        ).fetchone()
        if has_user_role is None:
            raise RuntimeError(
                "Default roles were not seeded (missing id=1 in roles). "
                "Check DATABASE_URL points at this stack's Postgres (in Docker use host `db`, not host.docker.internal)."
            )


def ensure_schema_compatibility() -> None:
    """Patch legacy deployments missing newer columns.

    Some environments were initialized before the current ``users`` model fields
    existed and have no Alembic revision history yet. This keeps deployments
    running by adding missing columns in-place.
    """
    with engine.begin() as conn:
        users_table = conn.execute(text("SELECT to_regclass('public.users')")).scalar()
        if users_table is None:
            return

        conn.execute(
            text(
                """
                ALTER TABLE users
                ADD COLUMN IF NOT EXISTS first_name VARCHAR(120) NOT NULL DEFAULT '',
                ADD COLUMN IF NOT EXISTS last_name VARCHAR(120) NOT NULL DEFAULT '',
                ADD COLUMN IF NOT EXISTS date_of_birth TIMESTAMP NULL,
                ADD COLUMN IF NOT EXISTS phone VARCHAR(120) NULL,
                ADD COLUMN IF NOT EXISTS gender VARCHAR(60) NULL,
                ADD COLUMN IF NOT EXISTS is_active BOOLEAN NOT NULL DEFAULT true,
                ADD COLUMN IF NOT EXISTS created_at TIMESTAMP NOT NULL DEFAULT NOW(),
                ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP NOT NULL DEFAULT NOW()
                """
            )
        )
        products_table = conn.execute(text("SELECT to_regclass('public.products')")).scalar()
        if products_table is not None:
            conn.execute(
                text(
                    """
                    ALTER TABLE products
                    ADD COLUMN IF NOT EXISTS is_rating FLOAT NOT NULL DEFAULT 0.0,
                    ADD COLUMN IF NOT EXISTS is_popular BOOLEAN NOT NULL DEFAULT false,
                    ADD COLUMN IF NOT EXISTS size VARCHAR(60)[] NULL
                    """
                )
            )

            size_column = conn.execute(
                text(
                    """
                    SELECT udt_name, is_nullable
                    FROM information_schema.columns
                    WHERE table_schema = 'public'
                      AND table_name = 'products'
                      AND column_name = 'size'
                    """
                )
            ).first()

            if size_column is not None and size_column.udt_name != "_varchar":
                conn.execute(
                    text(
                        """
                        ALTER TABLE products
                        ALTER COLUMN size TYPE VARCHAR(60)[]
                        USING CASE
                            WHEN size IS NULL THEN '{}'::VARCHAR(60)[]
                            ELSE ARRAY[size::VARCHAR(60)]
                        END
                        """
                    )
                )

            if size_column is not None:
                conn.execute(text("UPDATE products SET size = '{}'::VARCHAR(60)[] WHERE size IS NULL"))
                conn.execute(
                    text(
                        """
                        ALTER TABLE products
                        ALTER COLUMN size SET DEFAULT '{}'::VARCHAR(60)[]
                        """
                    )
                )
                if size_column.is_nullable == "YES":
                    conn.execute(
                        text(
                            """
                            ALTER TABLE products
                            ALTER COLUMN size SET NOT NULL
                            """
                        )
                    )
        product_image_table = conn.execute(text("SELECT to_regclass('public.product_image')")).scalar()
        if product_image_table is not None:
            sub_image_column = conn.execute(
                text(
                    """
                    SELECT udt_name, is_nullable
                    FROM information_schema.columns
                    WHERE table_schema = 'public'
                      AND table_name = 'product_image'
                      AND column_name = 'sub_image'
                    """
                )
            ).first()

            if sub_image_column is not None and sub_image_column.udt_name != "_text":
                conn.execute(
                    text(
                        """
                        ALTER TABLE product_image
                        ALTER COLUMN sub_image TYPE TEXT[]
                        USING CASE
                            WHEN sub_image IS NULL THEN '{}'::TEXT[]
                            ELSE ARRAY[sub_image::TEXT]
                        END
                        """
                    )
                )

            if sub_image_column is not None:
                conn.execute(text("UPDATE product_image SET sub_image = '{}' WHERE sub_image IS NULL"))
                conn.execute(
                    text(
                        """
                        ALTER TABLE product_image
                        ALTER COLUMN sub_image SET DEFAULT '{}'::TEXT[]
                        """
                    )
                )
                if sub_image_column.is_nullable == "YES":
                    conn.execute(
                        text(
                            """
                            ALTER TABLE product_image
                            ALTER COLUMN sub_image SET NOT NULL
                            """
                        )
                    )


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()