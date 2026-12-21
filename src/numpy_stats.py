import numpy as np


def numpy_stats(records: list[dict]) -> list[str]:
    values = np.array([rec["danceability"] for rec in records])
    above_average = values[values > values.mean()]

    table = np.array([[rec["energy"], rec["danceability"]] for rec in records])
    return [
        "\nNumPy",
        f"Форма массива: {values.shape}",
        f"Среднее: {values.mean():.4f}",
        f"Максимум: {values.max():.4f}",
        f"Записей выше среднего: {len(above_average)}",
        f"Форма таблицы: {table.shape}",
        "Первые три строки (энергичность, танцевальность):",
        str(table[:3, :2]),
    ]
