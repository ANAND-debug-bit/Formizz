import unittest

from sqlalchemy import create_engine

from app import _normalize_database_url


class DatabaseUrlTestCase(unittest.TestCase):
    def test_render_postgres_url_uses_psycopg(self):
        self.assertEqual(
            _normalize_database_url("postgres://formizz:secret@db/formizz"),
            "postgresql+psycopg://formizz:secret@db/formizz",
        )
        self.assertEqual(
            _normalize_database_url("postgresql://formizz:secret@db/formizz"),
            "postgresql+psycopg://formizz:secret@db/formizz",
        )

    def test_existing_driver_and_sqlite_urls_are_unchanged(self):
        self.assertEqual(
            _normalize_database_url("postgresql+psycopg://formizz:secret@db/formizz"),
            "postgresql+psycopg://formizz:secret@db/formizz",
        )
        self.assertEqual(
            _normalize_database_url("sqlite:///formizz.db"),
            "sqlite:///formizz.db",
        )

    def test_psycopg_driver_loads_for_normalized_url(self):
        engine = create_engine(
            _normalize_database_url("postgresql://formizz:secret@localhost/formizz")
        )
        self.assertEqual(engine.dialect.driver, "psycopg")
        engine.dispose()


if __name__ == "__main__":
    unittest.main()
