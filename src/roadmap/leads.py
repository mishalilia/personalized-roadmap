"""Requests from schools that want a pilot, sent from the form on the landing page.

A request keeps who wrote, how to reach them, their school and what they wrote; the team reads them on the
review page. Nothing else is done with it: no mailing list, no tracking.
"""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path
from typing import Annotated
from uuid import uuid4

from pydantic import BaseModel, StringConstraints, field_validator

from .database import Database, as_database

Short = Annotated[str, StringConstraints(strip_whitespace=True, max_length=200)]


class LeadIn(BaseModel):
    name: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)
    ]
    email: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=3, max_length=254)
    ]
    school: Annotated[
        str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)
    ]
    website: Short = ""
    learners: Short = ""  # roughly how many learners a month, as the form offers it
    message: Annotated[
        str, StringConstraints(strip_whitespace=True, max_length=3000)
    ] = ""

    @field_validator("email")
    @classmethod
    def _an_address(cls, value: str) -> str:
        local, _, domain = value.partition("@")
        if not local or "." not in domain or " " in value:
            raise ValueError("Enter an email address we can reply to")
        return value


class Lead(LeadIn):
    id: str
    sent_at: datetime


class LeadStore:
    """Requests in one table, beside the accounts (roadmap.database)."""

    def __init__(self, database: Database | Path | str) -> None:
        self._db = as_database(database)
        with self._db.transaction() as tx:
            tx.execute(
                "CREATE TABLE IF NOT EXISTS leads ("
                " id TEXT PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL, school TEXT NOT NULL,"
                " website TEXT NOT NULL, learners TEXT NOT NULL, message TEXT NOT NULL, sent_at TEXT NOT NULL)"
            )

    def add(self, lead: LeadIn) -> Lead:
        saved = Lead(id=uuid4().hex, sent_at=datetime.now(UTC), **lead.model_dump())
        with self._db.transaction() as tx:
            tx.execute(
                "INSERT INTO leads (id, name, email, school, website, learners, message, sent_at)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    saved.id,
                    saved.name,
                    saved.email,
                    saved.school,
                    saved.website,
                    saved.learners,
                    saved.message,
                    saved.sent_at.isoformat(),
                ),
            )
        return saved

    def listed(self, limit: int = 200) -> list[Lead]:
        """Newest first."""
        with self._db.transaction() as tx:
            rows = tx.execute(
                "SELECT id, name, email, school, website, learners, message, sent_at FROM leads"
                " ORDER BY sent_at DESC LIMIT ?",
                (limit,),
            ).fetchall()
        return [
            Lead(
                id=row[0],
                name=row[1],
                email=row[2],
                school=row[3],
                website=row[4],
                learners=row[5],
                message=row[6],
                sent_at=datetime.fromisoformat(row[7]),
            )
            for row in rows
        ]
