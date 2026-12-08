#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point, TwistStamped

class ControlNode(Node):
    def __init__(self):
        super().__init__('control_node')
        self.declare_parameter('image_height', 480)
        self.declare_parameter('linear_speed', 0.2)

        self.linear_x = 0.0

        self.point_sub = self.create_subscription(Point,'/point',self.point_callback ,10)
        self.cmd_pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)


def main(args=None):
    rclpy.init(args=args)
    node = ControlNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
