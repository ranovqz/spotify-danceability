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
