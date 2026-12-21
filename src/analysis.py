def average(values: list[float]) -> float:
    return sum(values) / len(values)


def average_by(records: list[dict], field: str) -> dict:
    groups = {}
    for rec in records:
        key = rec[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(rec["danceability"])

    result = {}
    for key in groups:
        result[key] = average(groups[key])
    return result


def by_year(records: list[dict]) -> dict:
    selected = [rec for rec in records if 2010 <= rec["year"] <= 2019]
    return average_by(selected, "year")


def average_beats(records: list[dict]) -> float:
    beats = []
    for rec in records:
        if rec["tempo"] > 0:
            minutes = rec["duration_ms"] / 60000
            beats.append(rec["tempo"] * minutes)
    return average(beats)


def compare_groups(records: list[dict]) -> list[str]:
    hip_hop = []
    edm = []
    for rec in records:
        if rec["subgenre"] == "hip hop":
            hip_hop.append(rec["danceability"])
        if rec["genre"] == "edm":
            edm.append(rec["danceability"])

    first = average(hip_hop)
    second = average(edm)
    return [
        f"Hip-Hop ({len(hip_hop)} записей): {first:.4f}",
        f"EDM ({len(edm)} записей): {second:.4f}",
        f"Разница (Hip-Hop − EDM): {first - second:+.4f}",
    ]
