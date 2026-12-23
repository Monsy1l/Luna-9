from math import hypot

def rhs(y, mu, isp, up, east):
    r, phi, vr, vt, mass = y
    return (vr, vt / r,
            vt**2 / r - mu / r**2 + up / mass,
            -vr * vt / r + east / mass,
            -hypot(up, east) / (isp * 9.80665))

