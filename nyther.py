"""Named, insert-only notes. Use a trusted database path and authenticated scopes."""
import sqlite3
import unicodedata
from contextlib import closing


def _key(scope, name):
    if not isinstance(scope, str) or not scope.strip() or len(scope) > 128:
        raise ValueError("invalid scope")
    if not isinstance(name, str):
        raise ValueError("invalid name")
    name = unicodedata.normalize("NFC", name.strip().casefold())
    if not name or len(name) > 80:
        raise ValueError("invalid name")
    return scope, name


class Notes:
    def __init__(self, path):
        self._db = sqlite3.connect(path, timeout=3)
        with self._db:
            self._db.execute("""CREATE TABLE IF NOT EXISTS nyther_notes (
                scope TEXT NOT NULL, name TEXT NOT NULL, body TEXT NOT NULL,
                PRIMARY KEY(scope, name))""")

    def add(self, scope, name, body):
        """Return False if the original note was kept."""
        if not isinstance(body, str) or not body.strip() or len(body) > 4096:
            raise ValueError("invalid note")
        with self._db:
            row = self._db.execute("""INSERT INTO nyther_notes (scope, name, body)
                VALUES (?, ?, ?) ON CONFLICT(scope, name) DO NOTHING""",
                (*_key(scope, name), body))
            return row.rowcount == 1

    def read(self, scope, name):
        with closing(self._db.execute(
            "SELECT body FROM nyther_notes WHERE scope=? AND name=?",
            _key(scope, name)
        )) as cur:
            row = cur.fetchone()
            return row[0] if row else None

    def names(self, scope, after=None, limit=50):
        """Return up to `limit` (max 50) names of one scope, sorted, after the name `after`."""
        if type(limit) is not int or not 1 <= limit <= 50:
            raise ValueError("limit must be an integer from 1 to 50")
        after = "" if after is None else _key(scope, after)[1]
        with closing(self._db.execute(
            "SELECT name FROM nyther_notes WHERE scope=? AND name>? ORDER BY name LIMIT ?",
            (_key(scope, "x")[0], after, limit)
        )) as cur:
            return [row[0] for row in cur]

    def close(self):
        self._db.close()
