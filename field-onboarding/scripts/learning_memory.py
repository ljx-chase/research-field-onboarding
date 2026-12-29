"""Local opt-in study memory for Field Onboarding. Python 3.10+, standard library."""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
import unicodedata
from contextlib import closing
from datetime import datetime, timezone
from pathlib import Path

# Use a stable user path, never the process cwd or the installed skill directory.
BASE = Path.home() / "Documents" / "Codex" / ".field-onboarding"
DB = "learning.sqlite3"


def clean(value: str, limit: int = 180) -> str:
    text = " ".join(value.split())
    if not text or len(text) > limit or any(unicodedata.category(c) in ("Cc", "Cf") for c in text):
        raise ValueError(f"Expected 1 to {limit} visible characters")
    return text


def key(value: str) -> str:
    return " ".join(unicodedata.normalize("NFKC", clean(value, 80)).casefold().split())


def options():
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    for cmd in ("status", "enable", "pause", "topics"):
        actions.add_parser(cmd)
    clear = actions.add_parser("clear")
    clear.add_argument("--confirm-all", required=True, action="store_true")
    recall = actions.add_parser("recall", help="Omit topic only to resume the latest lesson")
    recall.add_argument("topic", nargs="?")
    save = actions.add_parser("save")
    forget = actions.add_parser("forget", help="Remove a topic, or one concept in that topic")
    for sub in (save, forget):
        sub.add_argument("topic")
        sub.add_argument("--version", type=int, required=True, help="From recall. New topic = 0")
    forget.add_argument("--concept")
    save.add_argument("--at", required=True, help="Current step, optionally a public locator")
    save.add_argument("--next", required=True, help="Next action")
    save.add_argument("--goal")
    save.add_argument("--alias", action="append", default=[])
    for flag in ("gap", "verified", "reported", "taught"):
        save.add_argument("--" + flag, action="append", nargs=2, default=[],
                          metavar=("CONCEPT", "BASIS"))
    return parser


def lookup(db, name):
    if name is None:
        row = db.execute("SELECT body FROM lessons ORDER BY version DESC LIMIT 1").fetchone()
    else:
        row = db.execute("SELECT body FROM lessons JOIN names USING(id) WHERE name=?",
                         (key(name),)).fetchone()
    return json.loads(row[0]) if row else None


def update_concepts(lesson, args, now):
    concepts = lesson["concepts"]
    seen = set()
    for status in ("taught", "reported", "gap", "verified"):
        for title, basis in getattr(args, status):
            ident = key(title)
            if ident in seen:
                raise ValueError("Give one evidence status per concept")
            seen.add(ident)
            previous = concepts.get(ident, {})
            old = previous.get("status")
            # Exposure or self-report cannot silently close a demonstrated gap.
            if old in ("gap", "verified") and status in ("taught", "reported"):
                continue
            if old == "reported" and status == "taught":
                continue
            item = dict(name=clean(title, 80), status=status, basis=clean(basis), updated=now)
            if status == "gap":
                item["since"] = previous.get("since", now)
            concepts[ident] = item


def write_lesson(db, lesson):
    db.execute("UPDATE settings SET revision=revision+1")
    version = db.execute("SELECT revision FROM settings").fetchone()[0]
    lesson["version"] = version
    ident = key(lesson["topic"])
    db.execute("INSERT INTO lessons VALUES(?,?,?) ON CONFLICT(id) DO UPDATE SET "
               "version=excluded.version, body=excluded.body",
               (ident, version, json.dumps(lesson, ensure_ascii=False)))
    for name in [lesson["topic"], *lesson["aliases"]]:
        if db.execute("SELECT 1 FROM names WHERE name=? AND id<>?", (key(name), ident)).fetchone():
            raise ValueError("Topic or alias already belongs to another lesson")
        db.execute("INSERT OR IGNORE INTO names VALUES(?,?)", (key(name), ident))
    return {"saved": True, "version": version, "topic": lesson["topic"]}


def dispatch(db, a):
    cmd = a.action
    if cmd == "enable":
        db.execute("CREATE TABLE IF NOT EXISTS settings(enabled INTEGER, revision INTEGER)")
        db.execute("CREATE TABLE IF NOT EXISTS lessons(id TEXT PRIMARY KEY, version INTEGER, body TEXT)")
        db.execute("CREATE TABLE IF NOT EXISTS names(name TEXT PRIMARY KEY, id TEXT REFERENCES "
                   "lessons(id) ON DELETE CASCADE)")
        db.execute("INSERT INTO settings SELECT 1,0 WHERE NOT EXISTS (SELECT 1 FROM settings)")
        db.execute("UPDATE settings SET enabled=1")
    enabled = bool(db.execute("SELECT enabled FROM settings").fetchone()[0])
    if cmd == "pause":
        db.execute("UPDATE settings SET enabled=0")
        return {"state": "paused"}
    if cmd == "clear":
        db.execute("DELETE FROM lessons")
        db.execute("UPDATE settings SET enabled=0")
        return {"cleared": True, "state": "paused"}
    state = "enabled" if enabled else "paused"
    if cmd in ("status", "enable") or (not enabled and cmd != "forget"):
        return {"state": state}
    if cmd == "topics":
        rows = db.execute("SELECT body FROM lessons ORDER BY version DESC")
        return {"state": state, "topics": [
            {k: doc[k] for k in ("topic", "aliases", "updated", "version")}
            for doc in map(lambda row: json.loads(row[0]), rows)]}
    lesson = lookup(db, a.topic)
    if cmd == "recall":
        return {"state": state, "lesson": lesson, "version": lesson["version"] if lesson else 0}
    if a.version != (lesson["version"] if lesson else 0):
        raise ValueError("Version conflict. Recall this topic again before merging")
    if cmd == "forget":
        if not lesson:
            raise ValueError("Unknown topic")
        if a.concept:
            if lesson["concepts"].pop(key(a.concept), None) is None:
                raise ValueError("Unknown concept")
            # Remove free-text context too, since it may repeat the forgotten point.
            lesson.update(at="", next="", goal="")
            result = write_lesson(db, lesson)
            return {**result, "forgot_concept_and_summary": True}
        db.execute("DELETE FROM lessons WHERE id=?", (key(lesson["topic"]),))
        return {"forgot_topic": True}
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    if not lesson:
        lesson = dict(topic=clean(a.topic, 80), aliases=[], concepts={}, goal="", created=now)
    lesson.update(at=clean(a.at), next=clean(a.next), updated=now)
    if a.goal is not None:
        lesson["goal"] = clean(a.goal)
    existing = {key(v) for v in [lesson["topic"], *lesson["aliases"]]}
    for alias in a.alias:
        if key(alias) not in existing:
            lesson["aliases"].append(clean(alias, 80))
            existing.add(key(alias))
    update_concepts(lesson, a, now)
    return write_lesson(db, lesson)


def run(argv=None):
    a = options().parse_args(argv)
    path = BASE / DB
    if BASE.is_symlink() or path.is_symlink():
        raise ValueError("Use a local memory directory without symlinks")
    if a.action == "enable":
        BASE.mkdir(mode=0o700, parents=True, exist_ok=True)
        path.touch(mode=0o600, exist_ok=True)
    if not path.is_file():
        return {"state": "disabled"}
    writing = a.action not in ("recall", "topics", "status")
    mode = "rw" if writing else "ro"
    with closing(sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True, timeout=5)) as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.execute("PRAGMA trusted_schema=OFF")
        if writing:
            db.execute("PRAGMA secure_delete=ON")
        with db:
            db.execute("BEGIN IMMEDIATE" if writing else "BEGIN")
            return dispatch(db, a)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        print(json.dumps(run(), ensure_ascii=False))
    except (ValueError, sqlite3.Error, OSError, KeyError, TypeError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False))
        sys.exit(1)
