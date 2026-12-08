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
    def point_callback(self, msg):
        height = float(self.get_parameter('image_height').value)
        speed = float(self.get_parameter('linear_speed').value)

        # W OpenCV Y=0 jest na górze okna
        if msg.y < (height / 2.0):
            self.linear_x = speed
            self.get_logger().info(f'Punkt powyżej środka (y={msg.y:.0f}) -> PRZÓD')
        else:
            self.linear_x = -speed
            self.get_logger().info(f'Punkt poniżej środka (y={msg.y:.0f}) -> TYŁ')

    def timer_callback(self):
        cmd = TwistStamped()
        cmd.header.stamp = self.get_clock().now().to_msg()
        cmd.twist.linear.x = self.linear_x
        cmd.twist.angular.z = 0.0
        self.cmd_pub.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = ControlNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
