from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Сохраняем графики в PNG без открытия окон.
import matplotlib.pyplot as plt


def create_chart(title: str, x_label: str, y_label: str):
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.set_title(title, loc="left", fontsize=16, weight="bold", pad=18, color="#16263f")
    ax.set_xlabel(x_label, labelpad=10)
    ax.set_ylabel(y_label, labelpad=10)
    ax.grid(axis="y", color="#e1e7ed")
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#adb9c6")
    ax.tick_params(length=0, pad=7, colors="#374960")
    return fig, ax


def save_chart(fig, path: Path) -> None:
    fig.savefig(path, dpi=160, bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def year_chart(years: dict, folder: Path) -> None:
    x = sorted(years)
    y = [years[year] for year in x]
    fig, ax = create_chart("Танцевальность в 2010–2019 годах",
                           "Год выпуска альбома", "Средняя танцевальность")
    ax.plot(x, y, marker="o", linewidth=2.5, color="#136f70")
    ax.set_xticks(x)
    ax.set_ylim(min(y) - 0.012, max(y) + 0.012)
    for i, year in enumerate(x):
        offset = -20 if i in (1, 4, 6, 9) else 12
        ax.annotate(f"{years[year]:.4f}", (year, years[year]),
                    xytext=(0, offset), textcoords="offset points", ha="center",
                    bbox={"facecolor": "white", "edgecolor": "none", "pad": 1})
    save_chart(fig, folder / "by_year.png")


def genre_chart(genres: dict, folder: Path) -> None:
    names = sorted(genres, key=genres.get, reverse=True)
    labels = [name.upper() if name in ("edm", "r&b") else name.title() for name in names]
    values = [genres[name] for name in names]
    fig, ax = create_chart("Танцевальность по жанрам",
                           "Жанр плейлиста", "Средняя танцевальность")
    colors = ["#08786f"] + ["#5474a5"] * (len(names) - 1)
    bars = ax.bar(labels, values, width=0.68, color=colors)
    ax.set_ylim(0, 1)
    ax.bar_label(bars, fmt="%.4f", padding=5)
    save_chart(fig, folder / "by_genre.png")


def tempo_chart(records: list[dict], folder: Path) -> None:
    tempos = [rec["tempo"] for rec in records if rec["tempo"] > 0]
    fig, ax = create_chart("Распределение темпа треков",
                           "Темп, ударов в минуту (BPM)", "Число записей")
    bins = range(0, int(max(tempos)) + 11, 10)
    ax.hist(tempos, bins=bins, color="#137b79", edgecolor="white")
    ax.set_xticks(range(0, int(max(tempos)) + 21, 20))
    ax.set_xlim(0, bins[-1])
    save_chart(fig, folder / "tempo.png")


def energy_chart(records: list[dict], folder: Path) -> None:
    energy = [rec["energy"] for rec in records]
    dance = [rec["danceability"] for rec in records]
    fig, ax = create_chart("Энергичность и танцевальность треков",
                           "Энергичность", "Танцевальность")
    ax.scatter(energy, dance, s=9, alpha=0.11, color="#234d94", linewidths=0)
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    save_chart(fig, folder / "energy.png")


def save_charts(records: list[dict], genres: dict, years: dict, folder: Path) -> None:
    folder.mkdir(exist_ok=True)
    year_chart(years, folder)
    genre_chart(genres, folder)
    tempo_chart(records, folder)
    energy_chart(records, folder)
