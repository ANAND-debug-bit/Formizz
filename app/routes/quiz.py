import os
import random
import json
from pathlib import Path

from flask import abort, current_app, flash, g, redirect, render_template, request, session, url_for
from sqlalchemy import Column, Integer, MetaData, Table, Text, create_engine, inspect, select

from ..models import is_valid_table_name, db, TestAttempt
from ..services.ai_grader import AIModelUnavailableError, AIRateLimitError


def _reset_quiz_state() -> None:
    session["quiz_state"] = {
        "active_quiz_table": None,
        "remaining_question_ids": [],
        "user_answers": [],
        "total_points": 0,
    }
    session.modified = True


def _get_quiz_state() -> dict:
    state = session.get("quiz_state")
    if not isinstance(state, dict):
        _reset_quiz_state()
        return session["quiz_state"]

    state.setdefault("active_quiz_table", None)
    state.setdefault("remaining_question_ids", [])
    state.setdefault("user_answers", [])
    state.setdefault("total_points", 0)
    return state


def _save_quiz_state(state: dict) -> None:
    session["quiz_state"] = state
    session.modified = True


def _get_user_engine():
    user = g.get("current_user")
    if user is None:
        abort(401)

    base_dir = current_app.config.get("USER_QUIZ_DB_DIR", current_app.instance_path)
    if current_app.config.get("TESTING") and os.path.abspath(str(base_dir)) == os.path.abspath(current_app.instance_path):
        base_dir = os.path.abspath(
            os.path.join(os.path.dirname(current_app.root_path), "tests", ".tmp_user_quiz_dbs")
        )
    os.makedirs(base_dir, exist_ok=True)
    db_path = Path(base_dir) / f"quiz_user_{user.id}.db"
    return create_engine(f"sqlite:///{db_path.as_posix()}")