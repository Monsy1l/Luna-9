import numpy as np
from model import rhs

def rk4_sled(y, dt, mu, isp, up, east):
    y = np.array(y, dtype=float)
    k1 = np.array(rhs(y, mu, isp, up, east))
    k2 = np.array(rhs(y + dt * k1 / 2, mu, isp, up, east))
    k3 = np.array(rhs(y + dt * k2 / 2, mu, isp, up, east))
    k4 = np.array(rhs(y + dt * k3, mu, isp, up, east))

    return y + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)