from pathlib import Path
import argparse
import pandas as pd

from src.importer import load_raw_data, clean_data
from src.db import init_db, insert_set, insert_track


def import_set(
    file_path: Path,
    name: str,
    venue: str | None,
    set_date: str | None,
    duration_minutes: int | None,
) -> int:
    init_db()

    df = load_raw_data(file_path)
    df = clean_data(df)

    set_id = insert_set(
        name=name,
        source_file=file_path.name,
        venue=venue,
        set_date=set_date,
        duration_minutes=duration_minutes,
    )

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

    return set_id


def main() -> None:
    parser = argparse.ArgumentParser(description="Import a Rekordbox history file into SQLite")

    parser.add_argument("file", type=Path, help="Path to Rekordbox TXT history file")
    parser.add_argument("--name", required=True, help="Set name")
    parser.add_argument("--venue", default=None, help="Venue name")
    parser.add_argument("--date", default=None, help="Set date YYYY-MM-DD")
    parser.add_argument("--duration", type=int, default=None, help="Set duration in minutes")

    args = parser.parse_args()

    set_id = import_set(
        file_path=args.file,
        name=args.name,
        venue=args.venue,
        set_date=args.date,
        duration_minutes=args.duration,
    )

    print(f"Imported set_id={set_id}")


if __name__ == "__main__":
    main()