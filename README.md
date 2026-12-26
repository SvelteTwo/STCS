# STCS — Space Trash Cleaning System

Modular orbital debris collection and deorbit concept featuring a cassette pod, ion propulsion, robotic manipulator arms, and a Python mass/separation dynamics model.

## Repository Contents

- `SpaceSystem.py` — baseline physical simulation (Tsiolkovsky propellant sizing, CoM shift, transverse inertia, axial thruster trim torque, and coupled translation/rotation recoil on pod release).
- `Newvariant.png` — system architecture schematic.
- `visual proof of concept.jpeg` — Kerbal Space Program orbital testbed screenshot (visual layout and thrust reference, not a 1:1 CAD match to the 1D mass model).

## Visuals

![STCS System Schematic](Newvariant.png)

<img src="./visual%20proof%20of%20concept.jpeg" alt="STCS KSP Orbital Testbed" width="900">

![Trash Collector orbital testbed with active ion propulsion](TrashCollectorKerbal.png)

## Running the Simulation

Requires Python 3.10+ (standard library only):

```bash
python SpaceSystem.py
```

## Baseline Simulation Summary (`SpaceSystem.py`)

### Assumptions
* **Core dry mass (`CORE_DRY_KG`):** 1800.0 kg
* **Ion engine specific impulse (`ISP_ION_S`):** 3000 s
* **Mission ΔV (`DV_MISSION_MS`):** 450 m/s
* **Ion engine thrust (`ION_THRUST_N`):** 0.1 N
* **Thruster Y-offset (`THRUSTER_Y_OFFSET_M`):** 0.01 m
* **Reference burn time (`BURN_TIME_S`):** 10 s
* **Pod separation speed (`SEPARATION_SPEED_MS`):** 0.2 m/s
* **Deorbit ΔV (`DV_DEORBIT_MS`):** 200 m/s
* **Deorbit thruster specific impulse (`ISP_DEORBIT_S`):** 220 s[cite: 12]

| Metric | Value | Notes |
| :--- | :--- | :--- |
| Xenon propellant (450 m/s) | 50.1 kg | Conservative sizing against full initial dry mass |
| Mass (Before / After Pod 4 release) | 3298.3 / 2892.3 kg | Includes 5 pods + core + xenon |
| CoM_x (Before / After) | -0.052 / -0.228 m | Shift of -0.176 m along X |
| Transverse inertia $I$ (Before / After) | 4020 / 3294 kg·m² | About station CoM |
| Ion axial acceleration | 0.000030 → 0.000035 m/s² | At 0.1 N thrust |
| Trim torque & 10 s impulse | 0.0010 N·m (0.010 N·m·s) | From 0.01 m Y-offset |
| Pod 4 recoil impulse | 58.3 N·s | Coupled translation + rotation (`r = +1.428 m`) |
| Station $\Delta V_y$ / spin rate | 0.0202 m/s / 1.449 deg/s | Post-separation reference frame |

## Limitations & Next Steps

- Point-mass 1D axial layout; KSP model serves as a visual/operational testbed rather than exact inertial geometry.
- Next: refine RCS/reaction-wheel desaturation budgets and expand the 4-page concept paper.
