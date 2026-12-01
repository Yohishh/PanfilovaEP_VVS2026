import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).with_name("maze.db")
HISTORY_COLUMNS = ("Игрок", "Размер", "Сложность", "Итог", "HP", "Дата и время")

SCHEMA = """
CREATE TABLE IF NOT EXISTS players (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE CHECK (length(trim(name)) BETWEEN 1 AND 24)
);

CREATE TABLE IF NOT EXISTS games (
    id INTEGER PRIMARY KEY,
    player_id INTEGER NOT NULL,
    width INTEGER NOT NULL CHECK (width BETWEEN 3 AND 20),
    height INTEGER NOT NULL CHECK (height BETWEEN 3 AND 20),
    difficulty TEXT NOT NULL,
    result TEXT NOT NULL CHECK (result IN ('Победа!', 'Проигрыш')),
    hp INTEGER NOT NULL CHECK (hp BETWEEN 0 AND 100),
    played_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (player_id) REFERENCES players (id)
);
"""


def ReadPlayerName(text):
    name = text.strip()
    if not 1 <= len(name) <= 24:
        raise ValueError("Введи имя игрока длиной от 1 до 24 символов.")
    return name


def InitDatabase(db):
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA)


def SaveResult(player_name, game):
    with closing(sqlite3.connect(DB_PATH)) as db, db:
        InitDatabase(db)
        db.execute("""
            INSERT INTO players (name) VALUES (?)
            ON CONFLICT (name) DO NOTHING
        """, (player_name,))
        player_id = db.execute(
            "SELECT id FROM players WHERE name = ?", (player_name,)
        ).fetchone()[0]

        db.execute("""
            INSERT INTO games (player_id, width, height, difficulty, result, hp)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (player_id, game.width, game.height, game.difficulty, game.result, game.hp))


def ReadHistory():
    with closing(sqlite3.connect(DB_PATH)) as db:
        InitDatabase(db)
        return db.execute("""
            SELECT players.name, games.width || '×' || games.height,
                   games.difficulty, games.result, games.hp,
                   datetime(games.played_at, 'localtime')
            FROM games
            JOIN players ON games.player_id = players.id
            ORDER BY games.id DESC
            LIMIT 100
        """).fetchall()
