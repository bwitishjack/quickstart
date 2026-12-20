---
title: "Tension Strap Design and FEA"
type: coursework
course: "MEAM 2470"
subtitle: "Acrylic component design, finite element analysis, and experimental tensile testing"
date: 2025-09-26
tags:
  - Mechanical Design
  - SolidWorks
  - Finite Element Analysis
  - Materials Testing
---

## Project Overview

This project focused on designing an acrylic tension strap that could wrap around a specified obstacle while satisfying strength and displacement requirements. The strap needed to withstand a nominal tensile load of 400 N without breaking, remain below a maximum displacement of 6.35 mm at that load, and fail before reaching the 2,000 N force limit.

I developed the strap geometry in SolidWorks, evaluated it using SolidWorks Simulation, and used topology optimization to identify opportunities to remove material. I then tested the manufactured component on an MTS tensile testing machine and compared its measured behavior with the simulation results.

The completed design met the specified requirements. It supported a maximum experimental load of 671 N, displaced 2.21 mm at the nominal 400 N load, and maintained clearance around the obstacle during testing.



## Design Requirements and Results

| Requirement or measurement | Result | Outcome |
|---|---:|---|
| Nominal tensile load | 400 N | Met |
| Maximum permitted force | 2,000 N | Failed below limit |
| Maximum displacement at 400 N | 6.35 mm | Met: 2.21 mm |
| Experimental fracture force | 671 N | Within required range |
| Obstacle clearance | Maintained | Met |

The design successfully carried the required operating load while retaining a margin before fracture. Its measured failure force was above the 400 N minimum and below the 2,000 N upper limit.

## CAD Design and Optimization

I designed the strap in SolidWorks to satisfy the required dimensional constraints and wrap around the specified obstacle. The design process combined mechanical design principles with iterative simulation.

SolidWorks Simulation was used to evaluate stress and displacement under applied tensile loading. I also used the topology optimization tool to identify regions where material could potentially be removed while preserving the component's structural performance.

The goal was not simply to maximize strength. The strap needed to meet the specified load and displacement requirements with a reasonably optimized mass.

## Finite Element Analysis

I performed finite element analysis in SolidWorks Simulation to estimate the strap's stress distribution, displacement, and predicted fracture behavior.

The simulation predicted a fracture force of approximately 1,350 N. At nominal loading, it predicted a displacement of approximately 1.95 mm. A custom acrylic material was created in SolidWorks using tensile data from the course to improve the material representation.

### Mesh considerations

The simulation used a finite element mesh that may have been too coarse to accurately capture the stress concentrations around the strap's sharper corners. Mesh refinement would be a useful next step, particularly around geometric transitions and the eventual fracture locations.


## Experimental Tensile Testing

I tested the manufactured acrylic strap using an MTS tensile testing machine with a 50 kN load cell. The crosshead speed was set to 0.1 mm/s.

The strap reached a maximum force of 671 N before fracture. At the nominal 400 N load, its measured displacement was 2.21 mm, comfortably below the 6.35 mm limit. The strap also maintained clearance around the obstacle before and during the test.

The experimental force-displacement data showed that the design met the specified operating requirements.

### Experimental and simulated results

| Measurement | FEA prediction | Experimental result | Deviation |
|---|---:|---:|---:|
| Fracture force | 1,350 N | 671 N | 50.3% |
| Displacement at fracture | 6.38 mm | 3.92 mm | 38.6% |
| Displacement at 400 N | 1.95 mm | 2.21 mm | 13.3% |

The predicted and measured nominal-load displacements were relatively close. However, the simulation substantially overestimated the fracture force.

Several factors may explain this difference:

- **Material variability:** The actual acrylic may have had different mechanical properties from the material model, despite using course tensile data to create a custom SolidWorks material.
- **Manufacturing imperfections:** The manufactured strap was not fully symmetric and had a small missing section on its left side.
- **Mesh resolution:** The relatively large mesh elements may not have captured local stress concentrations and failure behavior accurately.

The experimental strap fractured at multiple locations, rather than at the single location anticipated by the simulation. This suggests that several regions reached their local strength limits during the test.

## Design Improvements

The experimental results identified the sharp corners of the strap as important stress-concentration regions. These corners were near the observed fracture locations.

I investigated adding fillets to the sharp corners and compared the original and revised geometries using SolidWorks Simulation. The revised geometry showed a noticeable reduction in stress at the expected failure location without a significant increase in mass.


A second opportunity for improvement was reducing the acrylic thickness. The report's comparison of class designs suggested that a geometrically optimized 1/4-inch design could still be heavier than a less extensively optimized 1/8-inch design. Using thinner acrylic was therefore identified as a potential way to reduce mass while retaining adequate structural performance.

## Conclusions

The tension strap successfully met its design requirements in experimental testing. It supported the required 400 N nominal load with only 2.21 mm of displacement, maintained obstacle clearance, and fractured at 671 N—below the specified 2,000 N limit.

The comparison between simulation and experiment demonstrated both the usefulness and limitations of finite element analysis. The predicted nominal-load displacement was relatively close to the measured value, but the fracture force was substantially overestimated. Material variability, manufacturing imperfections, and mesh resolution likely contributed to this discrepancy.

The project also identified practical improvements: adding fillets to reduce stress concentrations and exploring thinner acrylic to reduce mass.

## Individual Contributions

I completed the strap design, SolidWorks Simulation analysis, and topology optimization. I also manufactured and experimentally tested the strap, analyzed the force-displacement results, compared experimental performance with the FEA predictions, and evaluated potential design improvements.

## Tools and Methods

- SolidWorks CAD
- SolidWorks Simulation
- SolidWorks topology optimization
- Custom acrylic material definition using course tensile data
- MTS tensile testing machine
- 50 kN load cell
- Tensile testing at 0.1 mm/s crosshead speed
