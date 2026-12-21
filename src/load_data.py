import csv
from pathlib import Path


def parse_record(row: dict) -> dict:
    return {
        "id": row["track_id"],
        "genre": row["playlist_genre"],
        "subgenre": row["playlist_subgenre"],
        "year": int(row["track_album_release_date"][:4]),
        "danceability": float(row["danceability"]),
        "energy": float(row["energy"]),
        "tempo": float(row["tempo"]),
        "duration_ms": int(row["duration_ms"]),
    }


def load_data(path: Path) -> list[dict]:
    records = []
    with open(path, encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            records.append(parse_record(row))
    return records
