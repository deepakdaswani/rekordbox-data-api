from pathlib import Path
import pandas as pd

from src.importer import load_raw_data, clean_data
from src.db import init_db, insert_set, insert_track

DATA_FILE = Path("data/atico31_1_26.txt")


def main():
    print("🔹 Init DB")
    init_db()

    print("🔹 Loading data")
    df = load_raw_data(DATA_FILE)

    print("🔹 Cleaning data")
    df = clean_data(df)

    print(f"🔹 Rows: {len(df)}")

    # Crear SET
    set_id = insert_set(
        name="Set Atico 31/1/26",
        source_file=DATA_FILE.name,
        venue="Atico",
        set_date="2026-01-31",
        duration_minutes=75,
    )

    print(f"🔹 Created set_id={set_id}")

    # Insertar TRACKS
    for _, row in df.iterrows():
        track_data = (
            set_id,
            None if pd.isna(row["track_number"]) else int(row["track_number"]),
            None if pd.isna(row["title"]) else str(row["title"]),
            None if pd.isna(row["artist"]) else str(row["artist"]),
            None if pd.isna(row["album"]) else str(row["album"]),
            None if pd.isna(row["genre"]) else str(row["genre"]),
            None if pd.isna(row["bpm"]) else float(row["bpm"]),
            None if pd.isna(row["musical_key"]) else str(row["musical_key"]),
            None if pd.isna(row["duration_seconds"]) else int(row["duration_seconds"]),
            None if pd.isna(row["date_added"]) else row["date_added"].strftime("%Y-%m-%d"),
        )

        insert_track(track_data)

    print("🔥 DONE")


if __name__ == "__main__":
    main()