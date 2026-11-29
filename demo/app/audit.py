"""Transactional, tamper-evident chain. Root administrators remain trusted."""
from contextlib import contextmanager
import hashlib
import json
import sqlite3
from pathlib import Path

GENESIS = "0" * 64


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def event_hash(previous, payload):
    return hashlib.sha256((previous + canonical(payload)).encode()).hexdigest()


class Audit:
    def __init__(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.path = str(path)
        with self.connect() as db:
            db.executescript("""
                CREATE TABLE IF NOT EXISTS events (
                    seq INTEGER PRIMARY KEY, payload TEXT NOT NULL,
                    previous_hash TEXT NOT NULL, sha256_hash TEXT NOT NULL);
                CREATE TRIGGER IF NOT EXISTS no_update BEFORE UPDATE ON events
                    BEGIN SELECT RAISE(ABORT, 'append only'); END;
                CREATE TRIGGER IF NOT EXISTS no_delete BEFORE DELETE ON events
                    BEGIN SELECT RAISE(ABORT, 'append only'); END;
            """)

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=30)
        try:
            with db:
                yield db
        finally:
            db.close()

    @staticmethod
    def validate_rows(rows):
        previous = GENESIS
        for expected, row in enumerate(rows, 1):
            seq, payload, prior, digest = row
            if (seq != expected or prior != previous
                    or event_hash(prior, json.loads(payload)) != digest):
                return {"valid": False, "count": len(rows), "broken_at": seq}
            previous = digest
        return {"valid": True, "count": len(rows), "head": previous}

    def append(self, payload):
        with self.connect() as db:
            db.execute("BEGIN IMMEDIATE")
            rows = db.execute("SELECT * FROM events ORDER BY seq").fetchall()
            state = self.validate_rows(rows)
            if not state["valid"]:
                raise ValueError("Audit chain is invalid; refusing new interaction")
            previous = state["head"]
            digest = event_hash(previous, payload)
            db.execute("INSERT INTO events VALUES (?, ?, ?, ?)",
                       (len(rows) + 1, canonical(payload), previous, digest))
        return digest

    def read(self):
        with self.connect() as db:
            rows = db.execute("SELECT * FROM events ORDER BY seq").fetchall()
        return {"chain": self.validate_rows(rows), "events": [
            {"seq": seq, **json.loads(payload), "previous_hash": previous,
             "sha256_hash": digest} for seq, payload, previous, digest in rows]}
