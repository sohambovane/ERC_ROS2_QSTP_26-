#!/usr/bin/env python3

import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class RandomNumberPublisher(Node):
    def __init__(self):
        super().__init__('random_number_publisher')

        # Create publisher
        self.publisher_ = self.create_publisher(Float32,'/random_number',10)

        # Publish every 1 second (1 Hz)
        self.timer = self.create_timer(1.0, self.publish_random_number)

    def publish_random_number(self):
        msg = Float32()
        msg.data = random.uniform(0.0, 100.0)

        self.publisher_.publish(msg)

        self.get_logger().info(
            f'Published: {msg.data:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = RandomNumberPublisher()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()