import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    gazebo_folder = get_package_share_directory('turtlebot3_gazebo')
    gazebo_launch = os.path.join(gazebo_folder, 'launch', 'empty_world.launch.py')

    return LaunchDescription([
        IncludeLaunchDescription(PythonLaunchDescriptionSource(gazebo_launch)),

        Node(
            package='image_tools',
            executable='cam2image',
            parameters=[{'burger_mode': True, 'width': 640, 'height': 480}],
            remappings=[('image', 'image_raw')],
        ),

        Node(
            package='robot_vision_control',
            executable='vision_node',
            output='screen',
        ),

        Node(
            package='robot_vision_control',
            executable='control_node',
            output='screen',
        ),
    ])
