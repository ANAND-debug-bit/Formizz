import re
from datetime import datetime

from werkzeug.security import check_password_hash, generate_password_hash
from flask_sqlalchemy import SQLAlchemy


db = SQLAlchemy()

RESERVED_TABLE_NAMES = {"users", "test_attempts", "quiz_tables", "quiz_questions"}


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)

    def set_password(self, raw_password: str) -> None:
        self.password_hash = generate_password_hash(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password_hash(self.password_hash, raw_password)


class TestAttempt(db.Model):
    __tablename__ = "test_attempts"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    test_name = db.Column(db.String(255), nullable=False)
    score = db.Column(db.Integer, nullable=False)
    max_score = db.Column(db.Integer, nullable=False)
    answers = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "test_name": self.test_name,
            "score": self.score,
            "max_score": self.max_score,
            "percentage": round((self.score / self.max_score * 100) if self.max_score > 0 else 0),
            "created_at": self.created_at,
        }


class QuizTable(db.Model):
    __tablename__ = "quiz_tables"
    __table_args__ = (db.UniqueConstraint("user_id", "name", name="uq_quiz_tables_user_name"),)

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False, index=True)
    name = db.Column(db.String(255), nullable=False)
    questions = db.relationship(
        "QuizQuestion",
        backref="quiz_table",
        cascade="all, delete-orphan",
        lazy=True,
    )


class QuizQuestion(db.Model):
    __tablename__ = "quiz_questions"

    id = db.Column(db.Integer, primary_key=True)
    quiz_table_id = db.Column(db.Integer, db.ForeignKey("quiz_tables.id"), nullable=False, index=True)
    question = db.Column(db.Text, nullable=False)
    answer = db.Column(db.Text, nullable=False)
    answer_lines = db.Column(db.Integer, nullable=False, default=1)


def is_valid_table_name(table_name: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", table_name or ""))
