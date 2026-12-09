
# Day 46 – Robot Obstacle Detection using ROS 2

## Objective
Build a simulated robot obstacle detection system using ROS 2 publisher-subscriber communication.

## Concepts Learned
- ROS 2 Publisher and Subscriber
- ROS 2 Topics
- Float32 messages
- Python conditional statements
- Rule-based decision-making
- Simulated distance sensor
- Real-time obstacle detection

## System Architecture
Simulated Distance Sensor
        |
        v
ROS 2 Sensor Publisher
        |
        v
Topic: robot_distance
        |
        v
Obstacle Detector Subscriber
        |
        v
Robot Decision

## Sensor Simulation
The publisher generates changing distance readings:

150 cm -> 80 cm -> 30 cm -> 10 cm

The sequence repeats continuously at one-second intervals.

## Obstacle Detection Rules

| Distance | Robot Decision |
|---|---|
| Above 100 cm | SAFE |
| 51–100 cm | NORMAL |
| 11–50 cm | WARNING |
| 10 cm or below | STOP |

## Files
- obstacle_detector.py
- sensor_publisher.py

## Commands Used

Build:
colcon build --packages-select robot_learning

Load workspace:
source install/setup.bash

Run sensor publisher:
ros2 run robot_learning sensor_publisher

Run obstacle detector:
ros2 run robot_learning obstacle_detector

## Test Results

| Distance | Expected | Result |
|---|---|---|
| 150 cm | SAFE | PASS |
| 80 cm | NORMAL | PASS |
| 30 cm | WARNING | PASS |
| 10 cm | STOP | PASS |

## Result
Successfully implemented and tested a simulated ROS 2 obstacle detection system. The obstacle detector receives changing sensor readings and classifies them into four robot decision states.

## Next Learning Goal
Day 47 – Robot movement decisions and simulated motor control.
