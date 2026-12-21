from pathlib import Path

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
    ax.set_ylim(min(y) - 0.01, max(y) + 0.012)
    for year in x:
        ax.annotate(f"{years[year]:.3f}", (year, years[year]),
                    xytext=(0, 10), textcoords="offset points", ha="center")
    save_chart(fig, folder / "by_year.png")
