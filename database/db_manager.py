import sqlite3, datetime
from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "eco_vision.db"
def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(DB_PATH); c.row_factory = sqlite3.Row; return c
def init_db():
    c = get_connection()
    c.execute("CREATE TABLE IF NOT EXISTS analyses (id INTEGER PRIMARY KEY AUTOINCREMENT, filename TEXT NOT NULL, created_at TEXT NOT NULL, detections TEXT, classification TEXT)")
    c.commit(); c.close()
def add_analysis(filename, detections, classification):
    c = get_connection()
    cur = c.execute("INSERT INTO analyses (filename, created_at, detections, classification) VALUES (?,?,?,?)", (filename, datetime.datetime.now().isoformat(timespec="seconds"), detections, classification))
    c.commit(); i = cur.lastrowid; c.close(); return i
def list_analyses():
    c = get_connection(); rows = c.execute("SELECT id, filename, created_at, detections, classification FROM analyses ORDER BY id DESC").fetchall(); c.close()
    return [dict(r) for r in rows]
def get_analysis(aid):
    c = get_connection(); r = c.execute("SELECT id, filename, created_at, detections, classification FROM analyses WHERE id=?", (aid,)).fetchone(); c.close()
    return dict(r) if r else None
def stats():
    c = get_connection(); t = c.execute("SELECT COUNT(*) FROM analyses").fetchone()[0]; c.close(); return {"total_analyses": t}
init_db()