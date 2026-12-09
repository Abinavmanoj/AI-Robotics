
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class ObstacleDetector(Node):

    def __init__(self):
        super().__init__('obstacle_detector')

        self.subscription = self.create_subscription(
            Float32,
            'robot_distance',
            self.detect_obstacle,
            10
        )

    def detect_obstacle(self, msg):

        distance = msg.data

        if distance <= 10:
            decision = "STOP"
        elif distance <= 50:
            decision = "WARNING"
        elif distance <= 100:
            decision = "NORMAL"
        else:
            decision = "SAFE"

        self.get_logger().info(
            f'Distance: {distance} cm | Robot: {decision}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleDetector()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
