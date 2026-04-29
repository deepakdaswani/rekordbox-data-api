from pathlib import Path
import sqlite3


DB_PATH = Path("data/rekordbox_data.db")


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        source_file TEXT NOT NULL,
        venue TEXT,
        set_date TEXT,
        duration_minutes INTEGER
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tracks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        set_id INTEGER NOT NULL,
        track_number INTEGER,
        title TEXT,
        artist TEXT,
        album TEXT,
        genre TEXT,
        bpm REAL,
        musical_key TEXT,
        duration_seconds INTEGER,
        date_added TEXT,
        FOREIGN KEY (set_id) REFERENCES sets(id)
    )
    """)

    conn.commit()
    conn.close()


def insert_set(
    name: str,
    source_file: str,
    venue: str | None = None,
    set_date: str | None = None,
    duration_minutes: int | None = None,
) -> int:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO sets (name, source_file, venue, set_date, duration_minutes)
        VALUES (?, ?, ?, ?, ?)
        """,
        (name, source_file, venue, set_date, duration_minutes),
    )

    set_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return set_id


def insert_track(track_data: tuple) -> None:
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tracks (
            set_id,
            track_number,
            title,
            artist,
            album,
            genre,
            bpm,
            musical_key,
            duration_seconds,
            date_added
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        track_data,
    )

    conn.commit()
    conn.close()


def get_all_sets(conn):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, set_date, venue, duration_minutes
        FROM sets
        ORDER BY id DESC
    """)
    rows = cursor.fetchall()

    return [dict(row) for row in rows]


def get_tracks_by_set(conn, set_id):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT track_number, title, artist, bpm
        FROM tracks
        WHERE set_id = ?
        ORDER BY track_number
    """, (set_id,))

    rows = cursor.fetchall()
    return [dict(row) for row in rows]



def get_set_by_id(conn, set_id):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT id, name, set_date, venue
        FROM sets
        WHERE id = ?
    """, (set_id,))

    row = cursor.fetchone()
    return dict(row) if row else None


def get_bpm_stats(conn, set_id):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            AVG(bpm) as avg_bpm,
            MIN(bpm) as min_bpm,
            MAX(bpm) as max_bpm
        FROM tracks
        WHERE set_id = ?
        AND bpm IS NOT NULL
    """, (set_id,))

    row = cursor.fetchone()

    if row["avg_bpm"] is None:
        return None

    return dict(row) 
    
    


def get_bpm_progression(conn, set_id):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT track_number, bpm
        FROM tracks
        WHERE set_id = ?
        AND bpm IS NOT NULL
        ORDER BY track_number
    """, (set_id,))

    rows = cursor.fetchall()
    return [dict(row) for row in rows]


def get_top_tracks(conn, limit: int = 10):
    cursor = conn.cursor()
    cursor.execute("""
    SELECT 
        title,
        artist,
        COUNT(*) as play_count
    FROM tracks
    WHERE title IS NOT NULL
    GROUP BY title, artist
    ORDER BY play_count DESC
    LIMIT ? 
    """, (limit,))

    rows = cursor.fetchall()
    return [dict(row) for row in rows]


def get_set_playing_stats(conn, set_id: int):
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            s.id,
            s.name,
            s.duration_minutes,
            COUNT(t.id) as total_tracks
        FROM sets s
        LEFT JOIN tracks t ON s.id = t.set_id
        WHERE s.id = ?
        GROUP BY s.id
    """, (set_id,))

    row = cursor.fetchone()

    if row is None:
        return None

    duration = row["duration_minutes"]
    total_tracks = row["total_tracks"]

    if duration is None or duration == 0 or total_tracks == 0:
        return {
            "set_id": row["id"],
            "name": row["name"],
            "duration_minutes": duration,
            "total_tracks": total_tracks,
            "tracks_per_hour": None,
            "avg_minutes_per_track": None,
        }

    print 
    return {
        "set_id": int(row["id"]),
        "name": str(row["name"]),
        "duration_minutes": int(duration) if duration else None,
        "total_tracks": int(total_tracks),
        "tracks_per_hour": round(total_tracks / (duration / 60), 2) if duration else None,
        "avg_minutes_per_track": round(duration / total_tracks, 2) if total_tracks else None,
    }


def get_less_played_tracks(conn, limit: int = 10):
    cursor = conn.cursor()
    cursor.execute("""
    SELECT 
        title,
        artist,
        COUNT(*) as play_count
    FROM tracks
    WHERE title IS NOT NULL
    GROUP BY title, artist
    ORDER BY play_count ASC
    LIMIT ? 
    """, (limit,))

    rows = cursor.fetchall()
    return [dict(row) for row in rows]

    