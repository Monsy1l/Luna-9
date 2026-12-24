import math as m

def rhs(y, mu, isp, up, east):
    r, phi, vr, vt, mass = y
    dr = vr
    dphi = vt / r
    dvr = vt**2 / r - mu / r**2 + up / mass
    dvt = -vr * vt / r + east / mass
    dm = -m.hypot(up, east) / (isp * 9.80665)
    return (dr, dphi, dvr, dvt, dm)
