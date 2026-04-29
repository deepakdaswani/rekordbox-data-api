from fastapi import FastAPI
from src.db import get_connection, get_all_sets, get_tracks_by_set, get_set_by_id, get_bpm_stats, get_bpm_progression, get_top_tracks, get_set_playing_stats, get_less_played_tracks

app = FastAPI()


@app.get("/sets")
def read_sets():
    conn = get_connection()
    sets = get_all_sets(conn)
    conn.close()
    return sets


@app.get("/sets/{set_id}/tracks")
def read_tracks(set_id: int):
    conn = get_connection()
    tracks = get_tracks_by_set(conn, set_id)
    conn.close()
    return tracks


@app.get("/sets/{set_id}")
def read_set(set_id: int):
    conn = get_connection()
    result = get_set_by_id(conn, set_id)
    conn.close()

    if result is None:
        return {"error": "Set not found"}

    return result


@app.get("/sets/{set_id}/stats")
def read_stats(set_id: int):
    conn = get_connection()
    stats = get_bpm_stats(conn, set_id)
    conn.close()

    if stats is None:
        return {"error": "No data"}

    return stats


@app.get("/sets/{set_id}/bpm-progression")
def read_bpm_progression(set_id: int):
    conn = get_connection()
    data = get_bpm_progression(conn, set_id)
    conn.close()

    if not data:
        return {"error": "No BPM data found"}

    return data


@app.get("/stats/top-tracks")
def read_top_tracks(limit: int = 10):
    conn = get_connection()
    tracks = get_top_tracks(conn, limit)
    conn.close()

    if not tracks:
        return {"error": "No tracks found"}

    return tracks


@app.get("/sets/{set_id}/playing-stats")
def read_set_playing_stats(set_id: int):
    conn = get_connection()
    stats = get_set_playing_stats(conn, set_id)
    conn.close()

    print(type(stats), stats)

    if stats is None:
        return {"error": "Set not found"}

    return stats

@app.get("/stats/less-tracks")
def read_less_tracks(limit: int = 10):
    conn = get_connection()
    tracks = get_less_played_tracks(conn, limit)
    conn.close()

    if not tracks:
        return {"error": "No tracks found"}

    return tracks