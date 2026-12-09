
# Day 45 – ROS 2 Sensor Publisher and Subscriber

## Objective
Build a ROS 2 publisher and subscriber to exchange simulated robot distance sensor readings.

## Concepts Learned
- ROS 2 Publisher and Subscriber
- ROS 2 Topics
- Float32 message type
- Timer callback
- Subscriber callback
- Node communication

## Project Architecture

Sensor Publisher
       |
       v
Topic: /robot_distance
       |
       v
Sensor Subscriber

## Publisher
File: sensor_publisher.py

- Node name: sensor_publisher
- Message type: Float32
- Topic: robot_distance
- Published value: 150.0 cm
- Publishing interval: 1 second

## Subscriber
File: sensor_subscriber.py

- Node name: sensor_subscriber
- Subscribes to: robot_distance
- Receives Float32 messages
- Displays received distance readings.

## Commands Used

Start ROS 2:
source /opt/ros/jazzy/setup.bash

Build package:
colcon build --packages-select robot_learning

Load workspace:
source install/setup.bash

Run publisher:
ros2 run robot_learning sensor_publisher

List topics:
ros2 topic list

Monitor sensor:
ros2 topic echo /robot_distance

Run subscriber:
ros2 run robot_learning sensor_subscriber

## Expected Output

Received distance: 150.0 cm

## Result
Successfully implemented and tested ROS 2 publisher-subscriber communication using Python and Float32 messages.

## Next Learning Goal
Day 46 – Simulated distance sensor and robot obstacle detection.
