from math import exp, degrees

g = 9.80665

Mcore = 1800.0

# кг, м
debris = [180, 140, 90, 250, 60]
X = [-2.4, -1.2, 0.0, 1.2, 2.4]

F = 0.1

def prop(m, dv, isp):
    return m*(exp(dv/(isp*g)) - 1)


mpod = []
for d in debris:
    mpod.append(120 + d + prop(120 + d, 200, 220))

Mdry = Mcore + sum(mpod)
xe = prop(Mdry, 450, 3000)
print(f"Xenon for 450 m/s: {xe:.1f} kg")


def calc(skip=None):
    m = [Mcore + xe]
    x = [0]
    for i in range(5):
        if i == skip:
            continue
        m.append(mpod[i])
        x.append(X[i])

    M = sum(m)
    xc = sum(a*b for a, b in zip(m, x)) / M
    I = 0
    for a, b in zip(m, x):
        I += a*(b - xc)**2
    return M, xc, I


k = 3

before = calc()
after = calc(k)

torque = F*0.01

for name, (M, xc, I) in (("Before", before), ("After", after)):
    print(f"{name}: mass {M:.1f} kg | CoM_x {xc:+.3f} m | I {I:.0f} kg*m^2 | axial a {F/M:.6f} m/s^2 | "
          f"torque {torque:+.4f} N*m | 10 s burn {torque*10:+.3f} N*m*s")

M1, xc1, I1 = after
print(f"CoM_x shift (due to pod release): {xc1 - before[1]:+.3f} m")

# відділення
r = X[k] - xc1
P = 0.2 / (1/mpod[k] + 1/M1 + r*r/I1)

print(f"Release of Pod {k+1}: impulse {P:.1f} N*s | station dV_y {P/M1:.4f} m/s | spin {degrees(P*abs(r)/I1):.3f} deg/s")
print(f"Pod {k+1} deorbit propellant: {mpod[k] - 120 - debris[k]:.1f} kg")

print("\n--- dV sweep ---")
for dv in range(150, 750, 150):
    print(f"{dv:3d} m/s -> {prop(Mdry, dv, 3000):6.1f} kg xenon")
print(f"900 m/s -> {prop(Mdry, 900, 3000):6.1f} kg xenon")
