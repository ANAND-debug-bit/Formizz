import sqlite3
from pathlib import Path

from .models import QuizQuestion, QuizTable, TestAttempt, User, db, is_valid_table_name


def migrate_legacy_sqlite(app) -> None:
    """Copy the old per-file SQLite data into the single app database once."""
    uri = app.config.get("SQLALCHEMY_DATABASE_URI", "")
    if not uri.startswith("sqlite:///"):
        return
    if User.query.first() is not None:
        return

    instance_dir = Path(app.instance_path)
    users_db = instance_dir / "users.db"
    if not users_db.exists():
        return

    with sqlite3.connect(users_db) as connection:
        connection.row_factory = sqlite3.Row
        user_rows = connection.execute(
            "SELECT id, username, password_hash FROM users"
        ).fetchall()
        attempt_rows = []
        tables = {
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        }
        if "test_attempts" in tables:
            attempt_rows = connection.execute(
                "SELECT id, user_id, test_name, score, max_score, answers, created_at FROM test_attempts"
            ).fetchall()

    for row in user_rows:
        db.session.add(
            User(id=row["id"], username=row["username"], password_hash=row["password_hash"])
        )
    db.session.flush()

    for row in attempt_rows:
        db.session.add(
            TestAttempt(
                id=row["id"],
                user_id=row["user_id"],
                test_name=row["test_name"],
                score=row["score"],
                max_score=row["max_score"],
                answers=row["answers"],
                created_at=row["created_at"],
            )
        )

    for user in user_rows:
        quiz_db = instance_dir / f"quiz_user_{user['id']}.db"
        if not quiz_db.exists():
            continue
        _copy_quiz_file(user["id"], quiz_db)

    db.session.commit()


def _copy_quiz_file(user_id: int, quiz_db: Path) -> None:
    with sqlite3.connect(quiz_db) as connection:
        connection.row_factory = sqlite3.Row
        table_names = [
            row[0]
            for row in connection.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            )
        ]
        for table_name in table_names:
            if not is_valid_table_name(table_name):
                continue
            columns = {
                row[1] for row in connection.execute(f"PRAGMA table_info({table_name})")
            }
            if not {"question", "answer"}.issubset(columns):
                continue

            quiz_table = QuizTable(user_id=user_id, name=table_name)
            db.session.add(quiz_table)
            db.session.flush()

            select_sql = f"SELECT id, question, answer, answer_lines FROM {table_name}"
            if "answer_lines" not in columns:
                select_sql = f"SELECT id, question, answer, 1 AS answer_lines FROM {table_name}"

            for question in connection.execute(select_sql):
                db.session.add(
                    QuizQuestion(
                        quiz_table_id=quiz_table.id,
                        question=question["question"] or "",
                        answer=question["answer"] or "",
                        answer_lines=question["answer_lines"] or 1,
                    )
                )
