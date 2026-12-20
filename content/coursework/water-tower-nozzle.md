---
title: "Water Tower, Pump & Nozzle System"
type: coursework
course: "MEAM 3470 · Fall 2026"
subtitle: "Structural design, pump characterization, and nozzle optimization"
tags:
  - Fluid Mechanics
  - Mechanical Design
  - Structural Design
  - Pump Characterization
  - Experimental Testing
  - Fabrication
---

## Overview

Designed and fabricated a freestanding water tower and fluid delivery system for a competitive fluid mechanics demonstration. The project combined structural design, pump characterization, nozzle testing, and projectile-motion analysis.

Our team's strategy focused on maintaining a sustained water supply while delivering enough jet momentum to move a target puck. This required balancing tower height, structural stability, water flow rate, nozzle geometry, and operating duration.

The final tower consistently filled to approximately 4.0–4.5 gallons during the filling period and remained structurally stable throughout the competition.

## Project Results

| Metric | Result |
|---|---:|
| Predicted water volume | 3.9 gallons |
| Measured water volume | 4.0–4.5 gallons |
| Estimated volume prediction error | 8.97% |
| Blue conical nozzle exit velocity | 4.21 m/s |
| Tower height | 5 ft |
| Demonstration filling period | 150 seconds |
| Structural outcome | Stable during competition |

## 1. System Design and Competition Strategy

Water towers use elevation to store gravitational potential energy, providing water pressure without requiring continuous pumping during use.

For our project, we designed a tower and fluid delivery system to sustain water flow while moving a puck along a track. Our strategy emphasized stamina: we wanted the system to continue delivering water longer than competing teams while retaining sufficient jet momentum to move the puck.

We selected a tower height of approximately 5 ft. This provided useful elevation while allowing us to allocate more material to the structure and improve its stability.

## 2. Tower Structural Design

The tower used a combination of MDF boards and wooden dowels to create a lightweight but stable structure.

The wooden dowels were arranged in a truss configuration with cross-bracing. This arrangement allowed members to support tension and compression while limiting lateral movement.

Additional design features included:

- MDF boards between structural layers to provide horizontal support.
- Stabilizing beams extending outward from the base to distribute loads and resist tipping.
- 3D-printed joint connectors to connect the wooden dowels.
- A relatively short tower geometry to balance elevation, material usage, and structural stability.

![Structural truss and cross-bracing design](/images/projects/water-tower/Screenshot%202026-12-19%20205403.png)

### Joint and Bracing Design

I designed the tower's 3D-printed joint connectors and MDF bracing. The connector geometry provided interfaces between the wooden dowels, while the MDF elements helped reinforce the structure and reduce lateral movement.

![Custom 3D-printed structural connector](/images/projects/water-tower/Screenshot%202026-12-19%20205413.png)

The design prioritized a stable support structure capable of carrying the filled water container without excessive deformation or tipping.

## 3. Pump Characterization

To predict the amount of water the system could deliver, we experimentally characterized the pump at different delivery heights.

We measured flow rate at several pump heads and fitted a quadratic relationship to the resulting data to generate a pump head-flow (H-Q) curve.

![Combined pump head-flow rate characterization curve](/images/projects/water-tower/Screenshot%202026-12-19%20205438.png)

The resulting curve allowed us to estimate the pump's operating flow rate under the expected system conditions.

We used the pump characterization alongside the system's elevation and nozzle losses to predict the volume of water delivered during the competition.

## 4. Nozzle Characterization

I helped characterize the nozzle configurations by measuring the time required to drain a fixed 2 L volume at different bucket elevations.

The initial tests used a 5/8-inch inner-diameter hose without a nozzle.

| Elevation difference | Drainage time | Average flow rate |
|---:|---:|---:|
| 0.85 m | 15 s | 0.133 L/s |
| 1.35 m | 12 s | 0.167 L/s |
| 1.80 m | 10 s | 0.200 L/s |

We then compared three nozzle configurations: a 3/8-inch silver nozzle, a 1/4-inch blue conical nozzle, and a flat nozzle with an approximately 1 mm outlet.

### Flow Rate Comparison

| Configuration | 0.85 m | 1.35 m | 1.80 m |
|---|---:|---:|---:|
| No nozzle, 5/8-inch hose | 0.133 | 0.167 | 0.200 |
| Silver, 3/8-inch | 0.125 | 0.167 | 0.182 |
| Blue cone, 1/4-inch | 0.095 | 0.118 | 0.133 |
| Flat, approximately 1 mm | 0.015 | 0.020 | 0.024 |

*Flow rates in L/s.*

![Assembled water tower and fluid delivery experimental setup](/images/projects/water-tower/Screenshot%202026-12-19%20205504.png)

Increasing the elevation increased flow rate across all tested configurations. Reducing nozzle diameter generally decreased volumetric flow rate while increasing exit velocity.

The blue conical nozzle was particularly useful for illustrating this tradeoff. At an elevation difference of 1.80 m, it delivered approximately 0.133 L/s, compared with 0.200 L/s for the unrestricted hose.

Based on the measured flow rate and nozzle area, its estimated exit velocity was 4.21 m/s.

## 5. Jet Trajectory Analysis

We used projectile motion to estimate the water jet's trajectory.

For an exit velocity \(v\) and launch angle \(\theta\), the horizontal and vertical positions can be modeled as:

\[
x=v\cos(\theta)t
\]

\[
\Delta y=v\sin(\theta)t-\frac{1}{2}gt^2
\]

At an elevation difference of 1.80 m, the blue conical nozzle's estimated exit velocity was 4.21 m/s.

Over a horizontal distance of 2 m, the predicted vertical drop was approximately 1.11 m for a horizontal launch and 0.32 m for a launch angle of 30°.

This analysis showed that nozzle angle and height would need to be adjusted as the target moved farther away and the water level decreased.

## 6. Performance Predictions and Demonstration

Our model predicted approximately 3.9 gallons of water delivered over a 150-second filling period.

During the demonstration, we found that competing towers were generally around 6 ft tall, and the track's placement inside the Quain Fountain raised it approximately one foot above the ground. This reduced the effective elevation difference available to our system.

We adjusted our competition strategy by switching to a slightly smaller nozzle, approximately 0.2 inches in diameter, to prioritize jet velocity while preserving sufficient operating duration.

Across our rounds, the tower consistently filled to approximately 4.0–4.5 gallons over the 2.5-minute filling period.

Compared with the predicted 3.9 gallons, this represented a prediction error ranging from approximately 2.56% to 15.38%, with an estimated midpoint error of 8.97%.

The tower also remained structurally stable throughout the demonstration. Our rounds lasted approximately 4–5 minutes or longer, although exact drainage time was difficult to establish because we adjusted the nozzle height during operation.

## 7. Engineering Analysis and Takeaways

This project demonstrated the interaction between structural design and fluid system performance.

Increasing water elevation increased the available gravitational potential energy and flow rate. However, reducing nozzle diameter introduced a tradeoff between volumetric flow rate and jet velocity.

The pump and nozzle characterization experiments provided a basis for predicting system performance, while the competition demonstrated the importance of adapting the design to actual operating conditions.

The tower structure also demonstrated the value of truss arrangements, cross-bracing, and purpose-designed connectors in maintaining stability under load.

## Individual Contributions

My contributions included:

- Designed the water tower's 3D-printed joint connectors.
- Designed the MDF structural bracing.
- Fabricated the MDF bracing and helped construct the tower.
- Conducted nozzle characterization testing.
- Contributed to tower design and assembly.

The pump H-Q characterization and pump modeling were led by another team member, while the nozzle design and broader data analysis were collaborative efforts.

## Technical Methods and Tools

- 3D CAD and mechanical design
- 3D-printed structural connectors
- MDF design and fabrication
- Wooden dowel truss structures and cross-bracing
- Pump head-flow characterization
- Nozzle flow-rate experiments
- Bernoulli equation and hydraulic loss analysis
- Projectile motion and jet trajectory modeling
- Experimental data analysis

## Demonstration Videos

The following videos show the water tower and fluid delivery system during testing and demonstration.

{{< video-switcher
  id="water-tower-demo"
  videos="/images/projects/water-tower/IMG_2861.mp4,/images/projects/water-tower/IMG_2869.mp4"
  labels="Demonstration 1|Demonstration 2"
>}}

