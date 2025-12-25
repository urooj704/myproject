---
id: chapter-03-bipedal-locomotion
title: Bipedal Locomotion and Balance
sidebar_label: Bipedal Locomotion
---

# Bipedal Locomotion and Balance

## Overview

This chapter explores the unique challenges of bipedal (two-legged) locomotion for humanoid robots. Walking on two legs requires sophisticated balance control, gait generation, and disturbance rejection. We examine the fundamental principles that enable stable humanoid walking.

## Scope

- Bipedal walking dynamics and the inverted pendulum model
- Gait generation: Periodic motion patterns for walking
- Balance control: Center of mass and center of pressure management
- Walking stability: ZMP (Zero Moment Point) and related criteria

## Out of Scope

- Specific robot hardware designs
- Motor controller implementation
- Terrain adaptation algorithms
- Learning-based locomotion approaches

## Learning Objectives

- Explain why bipedal walking is challenging compared to wheeled locomotion
- Apply the inverted pendulum model for walking analysis
- Design gait patterns using ZMP criteria
- Implement balance controllers for disturbance rejection

## The Challenge of Bipedal Walking

Bipedal walking is inherently unstable:

| Aspect | Challenge |
|--------|-----------|
| **Limited support** | Two legs provide small support polygon |
| **High center of mass** | Makes tipping more likely |
| **Nonlinear dynamics** | Double support to single support transitions |
| **Environmental interaction** | Ground contact introduces complexity |

### Comparison: Bipedal vs. Wheeled

| Factor | Bipedal | Wheeled |
|--------|---------|---------|
| Terrain access | Excellent | Limited |
| Stability | Low (requires active control) | High (passive) |
| Energy efficiency | Lower | Higher |
| Complexity | High | Moderate |

## Inverted Pendulum Model

The simplest model for bipedal walking treats the robot as an inverted pendulum:

```
           Mass at top (center of mass)
                  |
                  | Length (leg)
                  |
            Pivot point (foot contact)
```

### Key Equations

For small angles, the inverted pendulum dynamics approximate:

```
θ_double_dot = (g/L) * sin(θ) - (u)/(m*L)
```

Where g is gravity, L is leg length, and u is control input.

## Gait Generation

A gait is a coordinated pattern of leg movements:

### Gait Phases

| Phase | Description | Duration (% of stride) |
|-------|-------------|------------------------|
| **Double support** | Both feet on ground | 20-40% |
| **Single support** | One foot on ground | 40-60% |
| **Swing** | Foot swings through air | 30-50% |

### Gait Parameters

- **Stride length**: Distance traveled per step
- **Step frequency**: Steps per second
- **Walking speed**: Distance per unit time
- **Duty factor**: Fraction of stride in single support

## Zero Moment Point (ZMP)

ZMP is the point on the ground where the total moment from ground reaction forces is zero:

### ZMP Criterion

For stable walking, ZMP must remain within the support polygon (convex hull of foot contact points).

### ZMP Equation

```
X_zmp = (Σ m_i * (z_i + g) * x_i - Σ m_i * x_i * z_double_dot_i) / (Σ m_i * (z_i + g))
```

Where m_i is mass of segment i, x_i and z_i are its coordinates.

## Balance Control Strategies

### 1. Ankle Strategy

- Adjust ankle torque to shift center of pressure
- Effective for small disturbances
- Limited by ankle torque capacity

### 2. Hip Strategy

- Use hip motion to shift center of mass
- Effective for larger disturbances
- Requires more energy

### 3. Step Strategy

- Take a corrective step to expand support polygon
- Effective for large disturbances
- Requires quick perception and response

## Summary

Bipedal locomotion presents unique challenges requiring sophisticated control. The inverted pendulum model provides analytical insight, ZMP criteria ensure stability, and multi-strategy balance controllers handle disturbances.

## Further Reading

- Research papers on humanoid walking (ASIMO, Atlas, etc.)
- ZMP stability theory literature
- Human gait analysis studies

## Related Chapters

- Module 2, Chapter 1: Kinematics and Dynamics (mathematical foundations)
- Module 2, Chapter 2: Control Theory (control implementation)
- Module 3, Chapter 3: Sensor Fusion (balance sensors)
