"""Сравнение синхронных рядов KSP и Python. Исходные файлы только читаются."""
import csv
from pathlib import Path
from math import isfinite, fsum

DATA = Path(__file__).resolve().parents[1] / "data"


def load(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(src)]
    if not rows or not all(isfinite(x) for r in rows for x in r.values()):
        raise ValueError(f"Пустые или некорректные данные в {path}")
    return rows


def compare(folder):
    ksp, model, control = (load(folder / name) for name in
                           ("ksp.csv", "model.csv", "control.csv"))
    times = [r["time_s"] for r in ksp]
    if any([r["time_s"] for r in rows] != times for rows in (model, control)):
        raise ValueError(f"{folder}: разные сетки времени")
    steps = [b - a for a, b in zip(times, times[1:])]
    if not steps or times[0] != 0 or min(steps) <= 0:
        raise ValueError(f"{folder}: проверьте время")

    def diff(key):
        return [m[key] - k[key] for m, k in zip(model, ksp)]

    def integral(values):
        return fsum(dt * (a + b) / 2 for dt, a, b in zip(steps, values, values[1:]))

    h, u, mass = map(diff, ("height_m", "v_vertical_m_s", "mass_kg"))
    result = dict(run=folder.name, rows=len(times), end_s=times[-1],
                  ksp_mass_loss_kg=ksp[0]["mass_kg"] - ksp[-1]["mass_kg"],
                  delta_height_m=h[-1], delta_vr_m_s=u[-1],
                  integral_delta_vr_m=integral(u))
    for key, series in (("height_m", h), ("vr_m_s", u), ("mass_kg", mass)):
        absolute = list(map(abs, series))
        result["mae_" + key] = fsum(absolute) / len(times)
        result["time_mae_" + key] = integral(absolute) / times[-1]
    return {k: f"{v:.6f}" if isinstance(v, float) else v for k, v in result.items()}


if __name__ == "__main__":
    import sys
    rows = [compare(DATA / f"run-{i:03}") for i in (9, 10, 11)]
    output = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]), lineterminator="\n")
    output.writeheader()
    output.writerows(rows)
