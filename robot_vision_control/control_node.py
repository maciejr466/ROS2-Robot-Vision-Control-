#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Point
from builtin_interfaces.msg import Duration
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

class ControlNode(Node):
    def __init__(self):
        super().__init__('control_node')
        self.declare_parameter('image_height', 240)
        self.declare_parameter(
            'ur_trajectory_topic',
            '/joint_trajectory_controller/joint_trajectory',
        )

        self.last_zone = None
        topic = self.get_parameter('ur_trajectory_topic').value

        self.point_sub = self.create_subscription(
            Point, '/point', self.point_callback, 10
        )
        self.ur_pub = self.create_publisher(JointTrajectory, topic, 10)

        self.ur_joint_names = [
            'shoulder_pan_joint',
            'shoulder_lift_joint',
            'elbow_joint',
            'wrist_1_joint',
            'wrist_2_joint',
            'wrist_3_joint',
        ]

        self.pose_up = [0.0, -1.57, 0.5, -1.57, -1.57, 0.0]
        self.pose_down = [0.5, -1.1, 1.4, -1.87, -1.57, 0.0]

        self.get_logger().info(f'Control_Node uruchomiony dla UR5 (topic: {topic})')
    def point_callback(self, msg):
        height = float(self.get_parameter('image_height').value)
        up = msg.y < (height/2.0)
        zone = 'up' if up else 'down'
        if zone == self.last_zone:
            return
        self.last_zone = zone
        target_positions = self.pose_up if up else self.pose_down
        self.send_ur5_trajectory(target_positions, duration_sec=2)
        self.get_logger().info(
            f'Punkt (y={msg.y:.0f}) -> UR5 pozycja {"GÓRA" if up else "DÓŁ"}'
        )
    def send_ur5_trajectory(self, positions, duration_sec=2):
        traj = JointTrajectory()
        traj.joint_names = self.ur_joint_names

        point = JointTrajectoryPoint()
        point.positions = positions
        point.time_from_start = Duration(sec=duration_sec, nanosec=0)

        traj.points = [point]
        self.ur_pub.publish(traj)

def main(args=None):
    rclpy.init(args=args)
    node = ControlNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
