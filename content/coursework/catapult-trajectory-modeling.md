---
title: "Catapult Launcher Design & Projectile Trajectory Modeling"
type: coursework
course: "MEAM 2480"
subtitle: "Adjustable mechanical launching, numerical projectile simulation, and experimental calibration"
tags:
  - Mechanical Design
  - Python
  - Numerical Simulation
  - Projectile Motion
  - Experimental Testing
  - Prototyping
---

## Project Overview

For MEAM 2480 Lab 1: Toss, our team designed an adjustable catapult capable of launching a 4-inch Styrofoam sphere containing a variable payload through an opening in a wall and onto a floor target.

The challenge was to accommodate several unknown conditions that would only be provided on demonstration day:

- Payload mass: 0–35 g
- Opening height: 0.5–2.0 m
- Distance to the wall: 0.5–2.5 m
- Distance to the target: 2.5–4.0 m

Rather than building a launcher optimized for one trajectory, we developed a system with adjustable launch angle and energy input. We also developed a Python model that searched for launch conditions satisfying both the wall-opening and target constraints.

The project combined mechanical prototyping, projectile motion, aerodynamic drag modeling, numerical integration, and experimental calibration.

## Mechanical Design

### Concept and mechanism

Our team selected a rubber-band-powered catapult because it provided a straightforward way to adjust both launch angle and stored energy.

The launcher used a long lever arm rotating around a fixed pivot. Rubber bands connected the arm to a fixed point on the launcher structure, storing elastic potential energy when the arm was pulled backward.

A movable projectile cup allowed the effective arm length to change. This was important because a configuration capable of producing a long-range launch would not necessarily be suitable for the shorter trajectories required under other conditions.

### Launch angle and energy adjustment

A circular adjustment board with holes spaced every 2.5 degrees was mounted around the pivot axis.

A removable stop inserted into these holes controlled the arm's forward stopping position and therefore the projectile's launch angle. The same mechanism also provided a repeatable way to set the pullback angle and control the energy stored in the rubber bands.

This allowed the launcher to accommodate different combinations of launch angle and initial velocity without rebuilding the mechanism.

### Fabrication

The launcher structure and base were fabricated primarily from 1/4-inch MDF obtained from the Rapid Prototyping Laboratory.

Other components included:

- A 1-inch-diameter cylindrical stock axle from the Precision Machining Laboratory.
- A wooden dowel used initially as the launch stop.
- A 3D-printed projectile cup.
- Screws and attachment points for the rubber bands.

The wooden dowel initially used as a stop tended to break at higher launch speeds. We replaced it with a long screwdriver that could fit into the adjustment holes and withstand the launch forces.

## Computational Projectile Model

A Python model was developed to determine the launch angle and initial velocity needed to pass through the wall opening and land within the target region.

The user supplied:

- Height of the opening
- Distance to the wall
- Distance to the target
- Total projectile mass, including payload

The model then searched candidate launch angles and velocities, simulated the trajectory, and selected a solution satisfying the geometric constraints.

### Projectile motion and aerodynamic drag

The projectile was modeled as a point mass moving in two dimensions under gravity and aerodynamic drag.

Unlike an ideal projectile model, the simulation included quadratic drag because the lightweight Styrofoam sphere was particularly sensitive to aerodynamic forces.

The drag magnitude was calculated as:

\[
F_d = \frac{1}{2}\rho C_d A v^2
\]

The model used:

| Parameter | Value |
|---|---:|
| Air density, \(\rho\) | 1.225 kg/m³ |
| Drag coefficient, \(C_d\) | 0.47 |
| Sphere diameter | 0.1016 m |
| Cross-sectional area | \(\pi(0.1016/2)^2\) |
| Gravitational acceleration | 9.8 m/s² |
| Integration timestep | 0.01 s |

Drag acted opposite the projectile's velocity. Its horizontal and vertical acceleration components were calculated from the current velocity at each timestep.

The simulation advanced position and velocity numerically until the projectile reached the ground. It also interpolated between the final above-ground and below-ground states to estimate the landing position.


### Searching for a feasible trajectory

The model first performed a coarse search across candidate launch angles and initial velocities.

For each candidate, it simulated the projectile and checked whether it passed through the permitted vertical opening at the wall.

Trajectories that missed the opening were eliminated. The remaining candidates were refined over a narrower velocity range to find a solution that also landed within the target window.

The final output included:

- Optimal launch angle
- Required initial launch speed
- Corresponding translational kinetic energy

The required projectile kinetic energy was calculated using:

\[
KE = \frac{1}{2}mv_0^2
\]

The model also accounted for the launcher's physical release geometry. Initial projectile position depended on the lever-arm length and launch angle, rather than assuming that the projectile began at the origin.

### Model assumptions

Several simplifying assumptions were necessary:

- Projectile rotation and spin were neglected.
- The drag coefficient was assumed constant.
- Aerodynamic drag was represented using a quadratic relationship.
- Numerical integration used a fixed timestep, introducing discretization error.
- Launcher energy losses were not fully represented in the idealized projectile trajectory model.

## Experimental Calibration

The computational model could predict the required launch velocity, but the physical launcher was controlled by its pullback angle.

A calibration procedure was therefore needed to connect the model's predicted velocity to a repeatable physical launcher setting.

### Accelerometer data collection

We conducted more than 50 launch trials, varying the pullback angle from approximately 2 to 59 degrees.

Three trials were recorded at each tested angle. An accelerometer located inside the Styrofoam projectile recorded the launch motion.

Python scripts processed the sensor data to isolate the launch interval, calculate acceleration magnitude, estimate the net acceleration after accounting for gravity, and integrate over the launch interval to estimate initial velocity.

This produced an experimental relationship between pullback angle and launch velocity.

### Calibration across different cup positions

A key challenge was that the same pullback angle did not produce the same launch velocity when the projectile cup was moved to a different position along the lever arm.

To account for this, our calibration process used angular momentum and the moment of inertia of the launcher assembly.

The analysis considered the contributions of the lever arms, cup, projectile, and supporting components. The calibrated relationship could then be adapted to different cup positions rather than relying on a single velocity-versus-angle curve.

The resulting process converted the model's required launch velocity into a required pullback setting for the selected launcher configuration.

## Demonstration Results

### Preliminary demonstration

During the preliminary demonstration, the launcher successfully demonstrated adjustable launch angle and energy input and achieved a launch distance greater than 4 meters.

This confirmed that the mechanism could generate the required range and that its adjustment system was functional.

### Final demonstration conditions

The final demonstration used the following parameters:

| Parameter | Value |
|---|---:|
| Target distance | 4.0 m |
| Distance to wall | 2.5 m |
| Opening center height | 0.5 m |
| Projectile mass | 13.7 g |

Our group submitted its model output fifth and subsequently performed the fifth launch.

The projectile contacted the lower string marking the wall opening, but landed approximately 1.1 m short of the full 4 m target distance.

The resulting score was 96 points:

| Scoring component | Points |
|---|---:|
| Model submission position | 46 |
| Contact with opening boundary | 50 |
| Landing within target scoring distance | 0 |
| **Total** | **96** |

Although the final launch undershot the target, it successfully reached the opening. This suggested that the predicted trajectory angle was reasonably close, while the physical launch speed was lower than expected.

## Model Accuracy and Error Analysis

The difference between predicted and observed performance highlighted several limitations in the model and physical launcher.

### Energy transfer losses

The computational model calculated the kinetic energy required at projectile release, but the physical launcher did not transfer all stored rubber-band energy into projectile motion.

Potential losses included:

- Friction within the launcher mechanism.
- Friction and resistance during lever-arm motion.
- Rubber-band fatigue over repeated launches.
- Energy transferred into movement of the launcher itself.

These effects reduced the actual release velocity relative to the calibrated prediction.

### Aerodynamic drag uncertainty

The model used a constant drag coefficient of 0.47, approximating a sphere.

However, the actual Styrofoam projectile had a relatively rough surface and included tape. Surface irregularities and asymmetry could have changed its effective aerodynamic behavior.

A more accurate model would require experimental characterization of the actual projectile or a more refined aerodynamic model.

### Mechanical repeatability

Repeated launches under standardized conditions produced landing positions within approximately 30 cm of one another.

Some of this variation was attributed to the fatigue of the ten rubber bands used in the launcher. As the bands underwent repeated stress-strain cycles, their elastic properties could change, affecting the stored energy.

The firing process also introduced some human variability, since the operator needed to remove the stop and hold the arm before release.

Additionally, loose assembly tolerances allowed some joints to shift, potentially changing the effective launch geometry.

## Future Improvements

Several changes could improve the launcher's performance and the accuracy of its predictive model.

**Increase the number of rubber bands.** Distributing the load across more bands could reduce the stress experienced by each band and improve consistency over repeated launches.

**Improve mechanical tolerances.** Tighter joints and locknuts could reduce unwanted shifting and preserve the accuracy of the angle adjustment mechanism.

**Stabilize the launcher base.** The launcher tended to lift at the rear during firing. Adding ballast or securing the base to the floor could reduce this motion and make energy transfer more consistent.

**Expand calibration testing.** Collecting more trials for each combination of pullback angle, launch angle, and cup position would improve the empirical relationship between launcher settings and projectile velocity.

**Refine the numerical model.** A smaller integration timestep, more extensive search ranges, and improved experimental drag and energy-transfer estimates could improve prediction accuracy.

## Conclusions

This project demonstrated the integration of mechanical design, computational modeling, and experimental calibration in a variable-trajectory launching system.

The adjustable catapult provided control over launch angle and stored energy through a removable stop, rubber-band arrangement, and movable projectile cup. The Python model incorporated quadratic aerodynamic drag and numerically searched for trajectories satisfying both the wall-opening and landing constraints.

Accelerometer measurements from more than 50 launches provided an experimental basis for calibrating pullback settings to launch velocity and adapting the calibration to different cup positions.

The final demonstration revealed that the model overestimated the physical launch performance, with the projectile passing through the opening but undershooting the target. The results highlighted the importance of accounting for energy-transfer losses, rubber-band fatigue, mechanical repeatability, and aerodynamic uncertainty.

## Team Project

This was a collaborative project completed with Victor Dang and Suhani Gupta.

The design, fabrication, computational modeling, calibration, and demonstration were team efforts. The project report does not specify a detailed division of individual responsibilities, so this page describes the work as a team project rather than assigning unverified contributions to individual members.

## Tools and Methods

- Python
- NumPy
- Matplotlib
- Numerical time-stepping integration
- Quadratic aerodynamic drag modeling
- Accelerometer data processing
- Solid mechanical prototyping
- MDF fabrication
- 3D printing
- Experimental calibration and testing
