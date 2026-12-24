import csv
import matplotlib.pyplot as plt
import numpy as np


def read_csv(file):
    time = []
    height = []
    speed = []
    mass = []

    with open(file, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            time.append(float(row["time_s"]))
            height.append(float(row["height_m"]))
            speed.append(float(row["v_vertical_m_s"]))
            mass.append(float(row["mass_kg"]))

    return time, height, speed, mass


def plot(run, name, title, time, ksp, model):
    plt.figure(figsize=(10, 5))
    plt.plot(time, ksp, label="KSP", linewidth=3)
    plt.plot(time, model, "--", label="Python", linewidth=2)
    plt.title(run)
    plt.xlabel("Время, с")
    plt.ylabel(title)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"../plots/{run}-{name}.png", dpi=150)
    plt.close()


for run in ["run-009", "run-010", "run-011"]:
    time, h1, v1, m1 = read_csv(f"../data/{run}/ksp.csv")
    model_time, h2, v2, m2 = read_csv(f"../data/{run}/model.csv")

    if time != model_time:
        raise ValueError(f"{run} — время в файлах не совпадает")

    a1 = np.gradient(v1, time)
    a2 = np.gradient(v2, time)

    plot(run, "height", "Высота, м", time, h1, h2)
    plot(run, "velocity", "Вертикальная скорость, м/с", time, v1, v2)
    plot(run, "acceleration", "Вертикальное ускорение, м/с²", time, a1, a2)
    plot(run, "mass", "Масса, кг", time, m1, m2)
