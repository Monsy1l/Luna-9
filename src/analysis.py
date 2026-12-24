import csv
import json
from solver import rk4_sled

for run in ["run-009", "run-010", "run-011"]:
    folder = f"../data/{run}"
    with open(f"{folder}/ksp.csv") as f:
        start = next(csv.DictReader(f))
    with open(f"{folder}/control.csv") as f:
        control = list(csv.DictReader(f))
    with open(f"{folder}/events.json", encoding="utf-8") as f:
        ev = json.load(f)

    h0 = float(start["height_m"])
    vr0 = float(start["v_vertical_m_s"])
    mass0 = float(start["mass_kg"])

    r0 = ev["R"] + ev["z"] + h0
    vt0 = ev["w0"] + ev["Omega"] * r0

    y = [r0, 0, vr0, vt0, mass0]
    rows = [[0.0, h0, vr0, abs(ev["w0"]), mass0]]

    for i in range(len(control) - 1):
        row = control[i]

        t = float(row["time_s"])
        end = float(control[i + 1]["time_s"])

        up = float(row["thrust_up_N"])
        east = float(row["thrust_east_N"])
        while end - t > 1e-10:
            dt = min(0.01, end - t)
            y = rk4_sled(y, dt, ev["mu"], ev["Isp"], up, east)
            t += dt

        height = y[0] - ev["R"] - ev["z"]
        horizontal = abs(y[3] - ev["Omega"] * y[0])
        rows.append([end, height, y[2], horizontal, y[4]])

    with open(f"{folder}/model.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["time_s", "height_m", "v_vertical_m_s", "v_horizontal_m_s", "mass_kg"])
        writer.writerows(rows)
