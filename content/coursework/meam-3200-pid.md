---
title: "PID Control of a Motorized Mechanical System"
course: "MEAM 3200"
subtitle: "MATLAB Simulation, Controller Tuning & Hardware Implementation"
collaborators:
  - "Owen Brazelton"
summary: "Implementation and iterative tuning of a PID controller for angular position control, progressing from MATLAB simulation to physical hardware testing."
tags:
  - Control Systems
  - PID Control
  - MATLAB
  - Mechatronics
  - Hardware Testing
---

## Overview

For the MEAM 3200 final project, Owen Brazelton and I implemented and tuned a proportional-integral-derivative (PID) controller to regulate the angular position of a motorized mechanical system. The objective was to stabilize a rotating lever at a horizontal reference position while accounting for disturbances, measurement noise, and the physical limitations of the hardware.

The project progressed from implementing a PID controller in MATLAB to evaluating simulated system behavior and testing the controller on physical hardware. Comparing these results revealed important differences between the idealized simulation and the real system, motivating several rounds of controller tuning.


## PID Controller Implementation

I implemented the integral and derivative terms and combined them with the proportional term to form the PID control law.

The integral term used trapezoidal numerical integration to accumulate error over time. The derivative term estimated the rate of change of error, with an initialization condition to avoid an artificial derivative spike at startup.

The resulting control law was:

\[
u(t)=K_p e(t)+K_i\int_0^t e(\tau)\,d\tau+K_d\frac{de(t)}{dt}
\]

where:

- \(K_p\) is the proportional gain.
- \(K_i\) is the integral gain.
- \(K_d\) is the derivative gain.
- \(e(t)\) is the difference between the desired and measured angular position.
- \(u(t)\) is the controller output.

## Simulation and Gain Tuning

Before testing the physical system, I used MATLAB simulation tools and the built-in PID Tuner to evaluate three gain combinations. The gains represented different tuning priorities: minimizing settling time, minimizing overshoot, and balancing responsiveness with stability.

| Test | \(K_p\) | \(K_i\) | \(K_d\) |
|---|---:|---:|---:|
| Fast response | 5614 | 407175 | 19.35 |
| Low overshoot | 2.23 | 0.985 | 1.26 |
| Intermediate | 5.60 | 3.92 | 2.00 |

The three configurations were evaluated under nominal conditions, external perturbations, and observation noise. Angular position, angular velocity, and control input were examined over the simulated tests.

The intermediate configuration (\(K_p=5.60,\ K_i=3.92,\ K_d=2.00\)) provided the strongest overall compromise in the reported simulation tests, particularly when comparing recovery from perturbations and sensitivity to measurement noise.

![Simulation results placeholder](/images/projects/meam-3200-pid/sim.png)

## Hardware Implementation and Iterative Tuning

The initial simulation-selected gains were transferred to the physical hardware. However, the measured response differed substantially from the simulated response. The controller reacted too slowly to move the lever from its initial position, while accumulated integral error eventually produced significant overshoot and subsequent correction.

Several physical effects helped explain this difference:

- Bearing friction was higher than anticipated in the simulation.
- The motor required additional thrust to lift the lever from its initial position.
- Motor friction, propeller inertia, vibration, and calibration differences introduced additional losses and uncertainty.
- The motor could only produce thrust in one direction, limiting the available corrective action.

To address the slow response, the proportional gain was progressively increased while the integral and derivative gains were adjusted based on observed behavior.

The final reported hardware configuration was:

| Gain | Value |
|---|---:|
| \(K_p\) | 21.51 |
| \(K_i\) | 82.54 |
| \(K_d\) | 1.40 |

This configuration produced a substantially faster response with minimal observed oscillation and overshoot during the reported tests.

![Hardware setup placeholder](/images/projects/meam-3200-pid/hardware-setup.svg)

## Disturbance Testing and Controller Analysis

The final controller configuration was also evaluated using deliberately induced perturbations. The hardware response demonstrated the controller's ability to recover from disturbances while maintaining the desired angular position.

The project highlighted the distinct roles of the three PID terms:

- **Proportional gain:** Determines the immediate corrective response to position error. Increasing it can improve response speed but may also increase overshoot and oscillation.
- **Integral gain:** Accumulates persistent error to reduce steady-state error, but excessive integral action can cause overshoot and reduce stability.
- **Derivative gain:** Responds to the rate of change of error, helping damp the response and reduce overshoot. It can also amplify the effects of measurement noise.

A key observation was that external perturbations and observation noise affected the system differently. Perturbations caused larger deviations in angular position, while observation noise produced more frequent fluctuations in angular velocity and control effort.

![Disturbance testing placeholder](/images/projects/meam-3200-pid/disturb.png)

## Engineering Skills

- PID controller implementation and tuning
- MATLAB simulation and response analysis
- Transient and steady-state performance evaluation
- Hardware testing and iterative parameter adjustment
- Analysis of disturbances, sensor noise, and physical system limitations
- Mechatronics and feedback control

## Project Information

**Course:** MEAM 3200

**Project:** Final Project — PID Hardware

**Collaborator:** Owen Brazelton
