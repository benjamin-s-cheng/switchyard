"""Length cap and a short block list. The router should not be the only guard."""

import os
import sqlite3
import threading
import time

BLOCKED = ("password is", "api key", "card number")


def check_policy(text, limit=500):
    body = text or ""
    reasons = []
    if len(body) > limit:
        reasons.append("over %d characters" % limit)
    lowered = body.lower()
    for phrase in BLOCKED:
        if phrase in lowered:
            reasons.append("blocked phrase")
            break
    return {"ok": not reasons, "reasons": reasons}


class Conversation:
    def __init__(self, path):
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        self._lock = threading.Lock()
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            """
            CREATE TABLE IF NOT EXISTS turns (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                specialist TEXT NOT NULL,
                text TEXT NOT NULL,
                reply TEXT NOT NULL,
                created_at REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def add(self, specialist, text, reply, created_at=None):
        now = time.time() if created_at is None else created_at
        with self._lock:
            with self.conn:
                self.conn.execute(
                    "INSERT INTO turns (specialist, text, reply, created_at) VALUES (?, ?, ?, ?)",
                    (specialist, text, reply, now),
                )

    def recent(self, limit=20):
        with self._lock:
            rows = self.conn.execute(
                "SELECT specialist, text, reply, created_at FROM turns ORDER BY id DESC LIMIT ?",
                (limit,),
            ).fetchall()
        found = [{"specialist": row[0], "text": row[1], "reply": row[2], "created_at": row[3]} for row in rows]
        found.reverse()
        return found

    def close(self):
        self.conn.close()
