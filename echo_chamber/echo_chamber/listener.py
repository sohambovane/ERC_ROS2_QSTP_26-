#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32


class RandomNumberSubscriber(Node):
    def __init__(self):
        super().__init__('random_number_subscriber')

        # Create subscriber
        self.subscription = self.create_subscription(
            Float32,
            '/random_number',
            self.listener_callback,
            10
        )

    def listener_callback(self, msg):
        received = msg.data
        doubled = received * 2

        self.get_logger().info(
            f'Received: {received:.2f}. Multiplied value: {doubled:.2f}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = RandomNumberSubscriber()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()