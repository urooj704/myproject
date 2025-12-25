---
id: chapter-01-intro-ros2-nervous-system
title: Introduction to ROS 2 and the Robotic Nervous System
sidebar_label: ROS 2 Overview
---

# Introduction to ROS 2 and the Robotic Nervous System

## Overview

This chapter introduces ROS 2 (Robot Operating System 2) as the foundational framework for robotic systems, exploring how it serves as the nervous system that connects sensing, processing, and actuation in humanoid robots.

## Scope

- ROS 2 architecture and design philosophy
- The robotic nervous system analogy: sensing, processing, acting
- Key ROS 2 concepts: nodes, topics, services, actions
- DDS (Data Distribution Service) as the underlying communication layer

## Out of Scope

- Specific Python implementation details (covered in implementation guides)
- Hardware-specific configurations
- ROS 2 installation procedures
- Specific robot models or platforms

## Learning Objectives

- Understand ROS 2's role in modern robotics
- Explain the nervous system analogy for robot architecture
- Identify key ROS 2 components and their relationships
- Describe how data flows through a robotic system

## The Robotic Nervous System

Think of a humanoid robot's architecture as analogous to the human nervous system:

| Biological Nervous System | Robotic Equivalent | ROS 2 Component |
|---------------------------|-------------------|-----------------|
| Sensory organs | Cameras, lidar, IMUs, tactile sensors | Topic publishers |
| Peripheral nerves | CAN bus, Ethernet, wireless links | DDS transport |
| Brain | Processing units, AI models | Nodes |
| Motor cortex | Motion planners, controllers | Action servers |
| Motor nerves | actuators, joints | Service clients |

## Core ROS 2 Concepts

### Nodes

A ROS 2 node is a computational unit that performs a specific task. Each node should have a single, well-defined purpose:

- **Sensing nodes**: Process sensor data (camera node, lidar node)
- **Processing nodes**: Run AI models, make decisions
- **Actuation nodes**: Control motors, execute motions

### Topics

Topics are named buses for asynchronous communication:

- **Publishers**: Nodes that send data (e.g., camera publishing images)
- **Subscribers**: Nodes that receive data (e.g., vision node subscribing to camera)
- **Unidirectional**: Data flows one way; no request-response

### Services

Services provide synchronous request-response communication:

- **Client**: Requests an action and waits for response
- **Server**: Receives request, processes, returns response
- **Use case**: Getting robot state, triggering non-blocking actions

### Actions

Actions support long-running tasks with feedback:

- **Goal**: The task to accomplish
- **Feedback**: Progress updates during execution
- **Result**: Final outcome when complete
- **Use case**: Navigation, manipulation tasks

## DDS Layer

ROS 2 uses DDS (Data Distribution Service) for its communication layer:

- **Quality of Service (QoS)**: Configurable reliability, durability
- **Discovery protocol**: Automatic node discovery on network
- **Transport options**: UDP, TCP, shared memory

## Summary

ROS 2 provides the infrastructure for building modular, maintainable robotic systems. Understanding its architecture—nodes, topics, services, and actions—enables developers to create sophisticated robot behaviors by composing simple components.

## Further Reading

- ROS 2 Design documentation
- DDS specification papers
- Research papers on robot software architecture

## Related Chapters

- Module 4, Chapter 1: Introduction to VLA (builds on ROS 2 foundations)
