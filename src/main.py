from pathlib import Path

from analysis import average_by, by_year, get_answers
from charts import save_charts
from load_data import load_data
from numpy_stats import numpy_stats


def main() -> None:
    folder = Path(__file__).resolve().parent.parent
    records = load_data(folder / "data" / "source.csv")
    if not records:
        print("В файле нет записей")
        return

    genres = average_by(records, "genre")
    years = by_year(records)
    lines = get_answers(records, genres, years)
    lines.extend(numpy_stats(records))

    text = "\n".join(lines)
    print(text)
    results = folder / "results"
    results.mkdir(exist_ok=True)
    (results / "answers.txt").write_text(text + "\n", encoding="utf-8")
    save_charts(records, genres, years, folder / "charts")


if __name__ == "__main__":
    main()
