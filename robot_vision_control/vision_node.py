#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from geometry_msgs.msg import Point
from cv_bridge import CvBridge
import cv2
import numpy as np

class VisionNode(Node):
    def __init__(self):
        super().__init__('vision_node')
        self.window_name = "robot control interface"
        self.bridge = CvBridge()
        self.callback_registered = False
        self.subscription = self.create_subscription(Image,'image_raw',self.listener_callback,10)
        self.point = None
        self.point_pub = self.create_publisher(Point, '/point', 10)
    

    def listener_callback(self, image_data):
        cv_image = self.bridge.imgmsg_to_cv2(image_data, desired_encoding='bgr8')
        height, width, _ = cv_image.shape
    
        if(self.point is not None):
            top_left = (self.point[0] - 50, self.point[1] - 50)
            bottom_right = (self.point[0] + 50, self.point[1] + 50)
            cv2.rectangle(cv_image, top_left, bottom_right, (0, 255, 0), 3)
        cv2.imshow(self.window_name, cv_image)
        if not self.callback_registered:
            cv2.setMouseCallback(self.window_name, self.draw_rectangle)
            self.callback_registered = True
        cv2.waitKey(25)
 
    def draw_rectangle(self, event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN: 
            self.point = (x,y)
            msg = Point()
            msg.x = float(x)
            msg.y = float(y)
            msg.z = 0.0
            self.point_pub.publish(msg)
            self.get_logger().info(f'point:  x={x}, y={y}')



def main(args=None):
    rclpy.init(args=args)
    node = VisionNode()
    rclpy.spin(node)
    cv2.destroyAllWindows()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
