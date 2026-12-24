import csv
import json
from solver import rk4_sled

with open("../data/run-010/ksp.csv") as kspf, open("../data/run-010/control.csv") as cf, open("../data/run-010/events.json", encoding="utf-8") as ef:
    kspf = list(csv.DictReader(kspf))
    control = list(csv.DictReader(cf))
    ev = json.load(ef)

    h0 = float(kspf[0]["height_m"])
    vr0 = float(kspf[0]["v_vertical_m_s"])
    mass0 = float(kspf[0]["mass_kg"])

    r0 = ev["R"] + ev["z"] + h0
    vt0 = ev["w0"] + ev["Omega"] * r0

    y = [r0, 0, vr0, vt0, mass0]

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

    print(end, height)