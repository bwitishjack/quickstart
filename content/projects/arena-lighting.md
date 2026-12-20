---
title: "Combat Robotics Arena Lighting"
type: projects
role: "Embedded Systems Developer"
status: "In Development"
summary: "Arduino-controlled RGBW lighting system with a Python graphical interface."
tags:
  - Robotics
  - Electronics
  - Arduino
  - Python
---

## Overview

This project involves developing an addressable LED lighting system for a combat robotics arena.

The system is designed to provide visual feedback during matches through programmable lighting sequences, countdowns, and match-state indicators.

## Hardware

The lighting system uses an Arduino microcontroller connected to an SK6812 RGBW LED strip.

The microcontroller receives serial commands and controls the LEDs to produce coordinated lighting effects.

## Software and Interface

A Python graphical interface provides a control panel for operating the arena lighting.

The interface communicates with the Arduino over a serial connection and provides controls for event-specific lighting sequences.

Implemented lighting behaviors include:

- Match countdown sequences.
- Match-state lighting.
- Red and blue introductory sequences.
- Knockout and unstick event effects.
- Rainbow and other lighting patterns.

## System Integration

The project combines embedded programming, serial communication, addressable LED control, and desktop application development.

A key design goal is to coordinate the Python interface and Arduino firmware while maintaining predictable behavior across the LED strip.

## Development Status

The system is under development. Current work focuses on reliable hardware communication, LED control, and refinement of the arena control interface.
