from pathlib import Path
import pandas as pd


COLUMN_MAPPING = {
    "#": "track_number",
    "Track Title": "title",
    "Artist": "artist",
    "Album": "album",
    "Genre": "genre",
    "BPM": "bpm",
    "Time": "duration",
    "Key": "musical_key",
    "Date Added": "date_added",
}



from io import StringIO

def load_raw_data(file_path: Path) -> pd.DataFrame:
    with open(file_path, encoding="utf-16") as f:
        lines = f.readlines()

    header = lines[0].strip("\n")
    data_lines = lines[1:]

    fixed_lines = [header]
    buffer = ""

    for line in data_lines:
        line = line.strip("\n")

        # Nueva fila real: empieza por número en la primera columna
        if line.strip() and line.strip().split("\t")[0].isdigit():
            if buffer:
                fixed_lines.append(buffer)
            buffer = line
        else:
            # Continuación de la fila anterior
            buffer += " " + line.strip()

    if buffer:
        fixed_lines.append(buffer)

    fixed_text = "\n".join(fixed_lines)

    df = pd.read_csv(StringIO(fixed_text), sep="\t")
    return df


def debug_data(df: pd.DataFrame) -> None:
    print("\nTipos:")
    print(df.dtypes)

    print("\nNulos:")
    print(df.isnull().sum())

    print("\nEjemplo géneros:")
    print(df["Genre"].dropna().unique()[:10])

    print("\nEjemplo BPM:")
    print(df["BPM"].head(10))

    print("\nFilas donde falta Artist:")
    print(df["Artist"].isnull().sum())


def time_to_seconds(value: str | None) -> int | None:
    if pd.isna(value):
        return None

    value = str(value).strip()
    if not value:
        return None

    parts = value.split(":")
    if len(parts) != 2:
        return None

    minutes, seconds = parts
    return int(minutes) * 60 + int(seconds)


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.rename(columns=COLUMN_MAPPING)

    keep_cols = [col for col in COLUMN_MAPPING.values() if col in df.columns]
    df = df[keep_cols].copy()

    text_columns = ["title", "artist", "album", "genre", "musical_key"]
    for col in text_columns:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()
            df[col] = df[col].replace({"": pd.NA})
            df[col] = df[col].str.replace("\n", " ", regex=False)

    if "track_number" in df.columns:
        df["track_number"] = pd.to_numeric(df["track_number"], errors="coerce").astype("Int64")

    if "bpm" in df.columns:
        df["bpm"] = pd.to_numeric(df["bpm"], errors="coerce")

    if "date_added" in df.columns:
        df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")

    if "duration" in df.columns:
        df["duration_seconds"] = df["duration"].apply(time_to_seconds)
        df = df.drop(columns=["duration"])

    return df
