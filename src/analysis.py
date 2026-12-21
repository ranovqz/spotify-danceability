def average(values: list[float]) -> float:
    return sum(values) / len(values)


def average_by(records: list[dict], field: str, column: str = "danceability") -> dict:
    groups = {}
    for rec in records:
        key = rec[field]
        if key not in groups:
            groups[key] = []
        groups[key].append(rec[column])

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


def get_answers(records: list[dict], genres: dict, years: dict) -> list[str]:
    values = [rec["danceability"] for rec in records]
    ids = {rec["id"] for rec in records}
    energy = average_by(records, "genre", "energy")
    best = max(genres, key=genres.get)
    peak = max(years, key=years.get)
    lines = [
        f"Прочитано строк без заголовка: {len(records)}",
        f"Уникальных треков по track_id: {len(ids)}",
        f"Средняя танцевальность: {average(values):.4f}",
        f"Лидер по средней танцевальности: {best} ({genres[best]:.4f})",
        "",
        "Средняя танцевальность по жанрам плейлистов",
    ]
    for genre in sorted(genres, key=genres.get, reverse=True):
        lines.append(f"{genre}: {genres[genre]:.4f} (энергичность {energy[genre]:.4f})")

    lines.append("\nПо году выпуска альбома (2010–2019)")
    for year in sorted(years):
        lines.append(f"{year}: {years[year]:.4f}")
    lines.append(f"Максимум за десятилетие: {peak} ({years[peak]:.4f})")

    lines.append("\nСравнение двух групп")
    lines.extend(compare_groups(records))
    lines.append("\nПримерное число ударов = темп × длительность в минутах")
    count = sum(1 for rec in records if rec["tempo"] > 0)
    lines.append(f"Среднее при BPM > 0 ({count} записей): {average_beats(records):.2f}")
    return lines
