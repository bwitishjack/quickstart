---
title: "Savonius Vertical-Axis Wind Turbine"
type: coursework
course: "MEAM 3470 · Fall 2026"
subtitle: "Iterative turbine design, experimental characterization, and performance modeling"
tags:
  - Mechanical Design
  - Fluid Mechanics
  - Experimental Testing
  - CAD
  - Fabrication
  - Engineering Analysis
---

## Overview

Designed, fabricated, and experimentally evaluated a Savonius vertical-axis wind turbine (VAWT) to generate electrical power from the motion of a moving test cart.

The project involved small-scale wind tunnel testing, aerodynamic scaling, mechanical design, prototype fabrication, failure analysis, and performance modeling.

Our team developed two full-scale turbine iterations. After the initial prototype underperformed because of excessive mass, rotational inertia, and structural issues, we redesigned the rotor to reduce weight and improve torque delivery. The revised turbine exceeded the 2 W electrical power requirement during its final demonstration.

## Project Results

| Metric | Result |
|---|---:|
| Peak electrical power | **6.63 W** |
| Average electrical power during primary demonstration | **3.59 W** |
| Required electrical power | 2.00 W |
| Final turbine mass | 2.22 kg |
| Initial turbine mass | 9.50 kg |
| Mass reduction | Approximately 77% |
| Peak measured rotor speed | 69.43 RPM |
| Predicted peak rotor speed | 72.9 RPM |
| Peak power prediction error | 6.1% |

## 1. Small-Scale Design and Experimental Testing

We initially evaluated several vertical-axis turbine configurations, including an H-rotor Darrieus, a three-blade Savonius, and a helical Savonius design.

We selected a two-stage, two-bladed Savonius rotor because of its self-starting behavior, low-speed torque production, and relatively simple construction. The two stages were rotated relative to one another to smooth torque delivery and improve startup behavior.

The small-scale prototype was fabricated using laser-cut acrylic and cardstock.

{{< gallery images="/images/projects/savonius-turbine/Screenshot%202026-12-19%20202252.png,/images/projects/savonius-turbine/Screenshot%202026-12-19%20202305.png" captions="Physical Turbine Detail|Redesigned CAD Model" >}}


### Wind Tunnel Characterization

We tested the turbine at wind speeds of 4.6, 6.4, and 7.9 m/s. The model started independently at each speed and reached the following rotational speeds:

| Wind speed | Rotor speed |
|---:|---:|
| 4.6 m/s | 138 RPM |
| 6.4 m/s | 352 RPM |
| 7.9 m/s | 479 RPM |

Electrical power was calculated using the measured voltage across a 20 Ω load resistor. The resulting power coefficients were approximately 0.024, 0.060, and 0.059.

These measurements informed our full-scale power and rotational-speed predictions.

## 2. Initial Full-Scale Prototype and Failure Analysis

The first full-scale design used three vertically stacked stages of two-bladed Savonius rotors. The turbine had a diameter of approximately 3.25 ft, a height of 3.44 ft, and a swept area of approximately 11.45 ft².

The initial design was based on scaling the small prototype, with an additional stage added to increase the available torque. During assembly, however, the intended blade overlap was not achieved.

{{< gallery images="/images/projects/savonius-turbine/Screenshot%202026-12-19%20202218.png,/images/projects/savonius-turbine/Screenshot%202026-12-19%20202226.png" captions="Initial Prototype|Full-Scale Assembly" >}}

### Testing and Failure Analysis

During the demonstration, the turbine struggled to maintain rotation and generated only approximately 0.002 W of electrical power.

Several mechanical and aerodynamic problems contributed to the poor performance:

- **Excessive mass:** At 9.5 kg, the rotor was approximately twice the class average.
- **High rotational inertia:** The large, heavy rotor required substantial torque to accelerate.
- **Shaft deflection:** The axle bent under the turbine's weight, causing inconsistent gear engagement.
- **Assembly constraints:** The final blade overlap was practically zero, reducing the intended aerodynamic benefit.
- **Mechanical losses:** Friction and drivetrain inefficiencies further reduced the available generator power.

An attempt to reduce the weight by removing internal supports resulted in structural collapse. This made it clear that the original multi-stage configuration was not a practical solution.

## 3. Redesigned Turbine

For the second iteration, we retained the Savonius drag-based operating principle but replaced the three-stage, two-blade configuration with a single-stage, three-bucket rotor.

The three buckets were spaced 120° apart to provide more consistent torque throughout rotation without requiring multiple stacked stages.

{{< gallery images="/images/projects/savonius-turbine/81820034191__5A54F867-A0AD-45EA-98EC-E3E878741432.jpg,/images/projects/savonius-turbine/Screenshot%202026-12-19%20202241.png" captions="Physical Prototype|CAD Design" >}}

### Structural and Mechanical Changes

The redesigned rotor incorporated:

- D-shaped MDF end ribs.
- Crescent-shaped intermediate ribs to support the blade coverings.
- Six ⅜-inch wooden dowel spars running the full 48-inch rotor height.
- Lightweight film blade coverings.
- A revised hub using four 6-inch hub plates and shaft collars.
- An open central region intended to allow airflow between the returning and advancing buckets.

We also removed the full-diameter end plates used in the original design.

The final rotor had a diameter of 0.776 m, a height of 1.22 m, and a swept area of 0.946 m².

The redesign reduced turbine mass from 9.5 kg to 2.22 kg, a reduction of approximately 77%.

## 4. Performance Modeling

We developed a rotational dynamics model to estimate turbine acceleration and electrical output during the demonstration.

The model incorporated estimated rotor inertia, generator characteristics, drivetrain gearing, and electrical loading.

The final configuration used a 5:1 gear ratio and a 15 Ω load resistor. Based on CAD mass properties and the measured turbine mass, the rotational moment of inertia was estimated to be 0.0829 kg·m².

The available wind power was estimated using:

\[
P_{\text{wind}}=\frac{1}{2}\rho A v^3
\]

The model also accounted for the generator's estimated internal resistance and back-EMF constant.

The predicted peak turbine speed was 72.9 RPM, with a predicted peak electrical power of 7.06 W in the comparison used for the final experimental analysis.

These predictions were idealized estimates and did not fully account for mechanical friction, drivetrain losses, generator inertia, or variations in aerodynamic torque.

## 5. Final Demonstration and Experimental Results

The redesigned turbine demonstrated substantially improved performance during the final demonstration.

Voltage and generator rotational speed were recorded at approximately 0.5-second intervals. Turbine speed was calculated by dividing the generator speed by the 5:1 gear ratio.

Electrical power was calculated using:

\[
P_e(t)=\frac{V(t)^2}{R_L}
\]

![Power results](/images/projects/savonius-turbine/data.png)

The turbine reached a maximum recorded voltage of 9.971 V, corresponding to a peak electrical power output of approximately **6.63 W** across the 15 Ω load.

Average electrical power during the primary demonstration was **3.59 W**.

Both measurements exceeded the 2 W design requirement.

The maximum measured generator speed was 347.17 RPM, corresponding to a turbine speed of 69.43 RPM. This was approximately 4.8% below the predicted peak rotor speed.

The experimental peak power of approximately 6.63 W was within 6.1% of the 7.06 W prediction.

The difference between predicted and measured performance may be attributed to bearing and air friction, drivetrain inefficiencies, generator losses, and uncertainty in the cart acceleration profile and aerodynamic torque model.

<video controls preload="metadata" style="width: 100%; max-width: 900px;">
  <source src="/images/projects/savonius-turbine/IMG_9692.mp4" type="video/mp4">
  Your browser does not support HTML video.
</video>

## 6. Conclusions

The project demonstrated the importance of balancing aerodynamic performance with mechanical losses, structural stiffness, and rotational inertia.

The initial prototype showed that increasing swept area alone does not guarantee improved power output. Excessive mass, structural deflection, and drivetrain losses can prevent a turbine from reaching its operating speed.

The second iteration substantially improved performance through a lighter rotor, simplified blade arrangement, and stiffer hub design. The final demonstration exceeded the electrical power target while achieving close agreement between predicted and measured peak performance.

## Individual Contributions

My contributions included:

- Designed and assembled the original small-scale and full-scale turbine prototypes.
- Conducted small-scale wind tunnel testing.
- Assisted with assembly of the second full-scale turbine iteration.
- Authored the initial full-scale design and failure-analysis portion of the final report.
- Developed and presented supporting small-scale design and testing materials.

The final redesign and performance modeling were collaborative team efforts.

## Technical Methods and Tools

- Mechanical design and CAD
- Laser cutting and prototype fabrication
- Wind tunnel experimentation
- Aerodynamic scaling and power coefficient analysis
- Rotational dynamics modeling
- Generator characterization and electrical power analysis
- Mechanical failure analysis and iterative design