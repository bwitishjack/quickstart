---
title: "Butane-Powered Water Rocket: Design & Trajectory Modeling"
course: "MEAM 2480"
subtitle: "Lab 3 and Lab 4 · Spring 2026"
tags:
  - Mechanical Design
  - Fluid Mechanics
  - Thermodynamics
  - Computational Modeling
  - Experimental Testing
---

## Project Overview

This project involved designing, fabricating, testing, and modeling a butane-powered water rocket. The objective was to develop a launcher-compatible rocket and a computational model capable of predicting its flight path and landing distance under specified launch conditions.

The project was completed in two stages. Lab 3 focused on developing the initial rocket design and a physics-based trajectory model. Lab 4 built on that work by improving aerodynamic stability, refining the launch procedure, and developing an optimization algorithm to identify launch parameters for a specified target.

The rocket used a two-liter bottle partially filled with water. Butane vaporization pressurized the bottle, forcing water through the nozzle and generating thrust. After the water was expelled, the rocket continued along a ballistic trajectory under gravity and aerodynamic drag.

**Team:** Jack Barsotti, Katherine Ke, and Sophia Ren  
**Course:** MEAM 2480, University of Pennsylvania  
**Lab Section:** 103  
**Project dates:** April–May 2026

## Rocket Design and Iteration

### Lab 3: Initial Stability Improvements

Initial launches exhibited significant inconsistency, including lateral drift, tumbling, and rotation about the rocket's longitudinal axis. These behaviors made landing distances difficult to predict.

To improve stability, a 50 g mass was added to the bottom of the bottle and secured with duct tape. This shifted the center of mass forward and reduced unwanted rotational motion. The resulting empty rocket system had a mass of approximately 130 g.

Although this modification improved performance, the rocket still exhibited instability during flight. The initial design provided the basis for further refinement in Lab 4.

### Lab 4: Final Rocket Design

The second stage of the project introduced several modifications to improve repeatability and aerodynamic stability.

- **Ballast holder:** A custom 3D-printed component securely housed the 50 g mass instead of relying solely on duct tape.
- **Aerodynamic profile:** The holder incorporated a smooth, pointed profile to reduce aerodynamic drag.
- **Safety padding:** Foam padding was attached to the end of the holder to meet the required impact-protection specification.
- **Stabilizing fins:** Three PLA fins were added near the nozzle end of the bottle. Their position increased the stabilizing effect of the separation between the center of mass and center of pressure.

The final empty rocket system had a mass of approximately 300 g. This represented a deliberate tradeoff: additional mass was accepted in exchange for improved stability and repeatability.


## Launch Procedure

The launch procedure was a major source of experimental variability. Because butane begins vaporizing immediately after being introduced into the bottle, leakage during setup could significantly reduce the available internal pressure.

For each launch, the bottle was first filled with the specified water quantity. Butane was then introduced, and the opening was sealed immediately to minimize gas loss.

In Lab 3, the bottle was sealed by hand using the palm. In Lab 4, the method was changed to use a finger to cover the nozzle. This provided a tighter fit and made it faster to invert the bottle and position it on the launcher.

The bottle was also rotated in a centripetal motion while pressure built up, helping reduce liquid movement and keeping butane away from the nozzle. The bottle was then aligned with the launch guide and released.

The improved sealing procedure produced more consistent launches during subsequent testing.

## Computational Propulsion and Trajectory Model

A central component of the project was developing a Python model to predict rocket performance from its physical launch parameters.

The model evolved from a landing-distance predictor in Lab 3 into a more comprehensive trajectory simulation and parameter-optimization tool in Lab 4.

### 1. Butane Thermodynamics and Internal Pressure

The model calculates internal pressure using an empirical vapor-pressure relationship for n-butane.

A phase-equilibrium calculation estimates how much butane remains liquid and how much vaporizes inside the bottle. This is important because liquid butane occupies part of the bottle's volume, changing the available gas headspace.

The model also accounts for compressed air in the bottle and the cooling associated with additional butane evaporation. As liquid butane vaporizes, latent heat is drawn from the surrounding contents, lowering the temperature and affecting internal pressure.

### 2. Variable-Mass Thrust

While water remains in the bottle, the rocket is modeled as a variable-mass system.

Water exits through the nozzle as a function of the pressure difference, nozzle area, and discharge coefficient. The resulting mass flow and exit velocity determine the thrust applied to the rocket.

As water leaves the bottle, the rocket's total mass decreases. The simulation updates the mass, pressure, thrust, and acceleration throughout the powered portion of the flight.

### 3. Ballistic Flight and Aerodynamic Drag

Once the water is exhausted or the pressure is no longer sufficient to provide useful thrust, the simulation transitions to ballistic flight.

The rocket then moves under gravity and aerodynamic drag until it reaches the ground. The model calculates the trajectory and landing distance, along with intermediate outputs such as:

- Initial internal pressure
- Burnout time
- Burnout velocity
- Maximum flight height
- Predicted landing distance

### 4. Rotational Stability Model

Lab 4 extended the simulation to include a simplified model of rotational stability.

The model approximates the center of mass and center of pressure as lumped locations. An offset between these locations generates a torque that produces angular acceleration and tends to align the rocket with its velocity vector.

The effects of the fins and nose geometry are represented through the center-of-pressure approximation rather than a detailed aerodynamic analysis.

### 5. Numerical Integration and Model Assumptions

The simulation advances the rocket's state using small numerical time steps. Lab 4 used a timestep of 0.001 seconds to approximate the continuous changes in pressure, mass, velocity, and position.

The model uses several simplifying assumptions:

- Water flow is treated as incompressible and quasi-steady.
- Heat transfer is simplified to latent cooling from butane evaporation.
- Aerodynamic coefficients are assumed constant.
- Atmospheric conditions are treated as uniform.
- Rotational behavior is approximated using lumped center-of-mass and center-of-pressure locations.

These assumptions reduce computational complexity while retaining the major physical effects governing the rocket's flight.


## Experimental Calibration

Several model parameters could not be measured directly, particularly the effective nozzle discharge coefficient and aerodynamic drag coefficient.

Experimental launch data was therefore used to calibrate the simulation. Predicted trajectories and landing distances were compared against measured results, and uncertain coefficients were adjusted to improve agreement.

### Lab 3 Calibration

The initial model used a discharge coefficient of 0.554 and a drag coefficient of 0.65 in its example calibrated configuration. An additional empirical multiplier of 0.8 was applied to the predicted landing distance.

The six recorded tests showed that the model could approximate some launch conditions reasonably well, but its errors varied substantially with water mass and launch angle. In particular, the model performed poorly for some high-water-mass, low-angle conditions.

This indicated that the modeled water-expulsion and thrust behavior required further calibration.

### Lab 4 Calibration and Parameter Search

The later model incorporated additional experimental observations and a more comprehensive flight simulation.

Water temperature was held near 37°C during much of the testing to reduce the number of changing variables. The team investigated the effects of water mass, butane mass, and launch angle.

Testing indicated that:

- Water quantities below approximately 250 g often resulted in inconsistent launches or launch failures.
- Approximately 7–8 g of butane was the lowest usable range identified during testing.
- Higher water and butane quantities could produce launch distances approaching 28 m.

The model then used a two-stage search algorithm. First, it sampled combinations of launch parameters across the selected ranges and scored each trajectory according to its landing distance and vertical position relative to the target opening. It then performed a more localized search around the best candidate to refine the solution.

The selected search ranges were:

| Parameter | Search range |
|---|---:|
| Water volume | 250–700 mL |
| Butane mass | 8–10 g |
| Launch angle | 25–80° |
| Water temperature | 37°C (fixed) |

The optimization process returned a set of launch parameters and a predicted trajectory for visual inspection.

## Experimental Results

### Lab 3 Demonstration

For the Lab 3 demonstration, the model predicted a landing distance of 12.7 m. The rocket traveled 14.7 m, corresponding to a reported prediction error of approximately 13.6%.

This was a relatively successful result, although the testing data showed that model accuracy varied significantly across different water masses and launch conditions.

The largest modeling uncertainty appeared to involve the water-expulsion and thrust calculations. Further pressure measurements and direct observation of water flow over time were identified as important next steps.

### Lab 4 Demonstration

For the final Lab 4 demonstration, the required launch conditions were:

| Requirement | Value |
|---|---:|
| Wall distance | 8.15 m |
| Wall opening center height | 6.4 m |
| Target distance | 22 m |

The optimization algorithm returned the following launch parameters:

| Parameter | Model prediction | Actual setup |
|---|---:|---:|
| Water temperature | 37°C | Approximately 37°C |
| Butane mass | 9.3 g | 9 ± 0.5 g |
| Launch angle | 48.8° | 50 ± 0.5° |
| Water volume | 539 mL | 540 ± 5 mL |

The rocket traveled **19.21 m**, relatively close to the required 22 m landing distance. However, it flew significantly above the target opening.

Comparison with the simulated trajectories suggested that an effective launch angle closer to 60° would produce a flight path more similar to the observed result. This indicated that the actual release angle or initial rotational motion differed from the nominal launcher setting.


## Discussion and Engineering Improvements

The two labs demonstrated that achieving a repeatable launch required more than a sufficiently powerful propulsion system.

The most significant sources of error were:

**Launch-angle variability:** The bottle did not always leave the launcher at the prescribed angle. Manual handling and release could introduce additional motion, making the effective launch angle different from the launcher setting.

**Butane leakage:** Butane vaporized rapidly during setup. Delays or an imperfect seal reduced the available pressure and contributed to inconsistent launches.

**Water-expulsion modeling:** The simplified thrust model did not perfectly capture the changing water flow and internal pressure. This contributed to differences between predicted and observed range.

**Aerodynamic uncertainty:** Constant aerodynamic coefficients and simplified rotational modeling could not fully represent the rocket's changing orientation and flight behavior.

The most valuable improvements would be a mechanically constrained release mechanism, more repeatable sealing, direct measurement of the actual launch angle from video, and additional repeated trials under identical conditions. Further model improvements could incorporate uncertainty bounds for launch angle, butane retention, and initial pressure.

## Individual and Team Contributions

This was a collaborative project completed with Katherine Ke and Sophia Ren. The reports describe the design, testing, and modeling as team efforts.

One specifically documented individual contribution was Jack's role in the Lab 4 launch procedure: he implemented the finger-sealing method that improved the fit over the earlier palm-sealing approach and helped reduce butane leakage during setup.

## Project Materials

- [Lab 3 model code](https://colab.research.google.com/drive/1BANK3q2SYwnO5z1NLdh99ZrvE2nSGlk2?usp=sharing)
- [Lab 4 model code](https://colab.research.google.com/drive/1vWJ4wyRSs458aBZ2XEzuzINBpIWvW0da?usp=sharing)
- [Rocket testing videos](https://drive.google.com/drive/folders/1OEiMOgtvz-7l8YUJPGbDEZfbq9-oi6Kc?usp=sharing)
- [Lab 4 demonstration video](https://drive.google.com/file/d/1TrmvoGtVDhdVJkjR9mLWWRBj4FWrxD9n/view?usp=sharing)
- [Rocket CAD files](https://drive.google.com/drive/folders/1ikqkTdnqhQY1AtZLQDvukpMCfi_eQKvL?usp=sharing)
