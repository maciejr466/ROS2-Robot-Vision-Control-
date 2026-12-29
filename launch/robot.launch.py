from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription
from launch.conditions import LaunchConfigurationEquals
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    robot_type = LaunchConfiguration('robot_type')
    ur_type = LaunchConfiguration('ur_type')
    ur_controller = LaunchConfiguration('ur_controller')

    turtlebot_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('turtlebot3_gazebo'),
                'launch',
                'empty_world.launch.py',
            ])
        ),
        condition=LaunchConfigurationEquals('robot_type', 'turtlebot'),
    )

    ur5_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([
                FindPackageShare('ur_robot_driver'),
                'launch',
                'ur_control.launch.py',
            ])
        ),
        launch_arguments={
            'ur_type': ur_type,
            'robot_ip': 'yyy.yyy.yyy.yyy',
            'use_mock_hardware': 'true',
            'initial_joint_controller': ur_controller,
            'launch_rviz': 'true',
        }.items(),
        condition=LaunchConfigurationEquals('robot_type', 'ur5'),
    )

    return LaunchDescription([
        DeclareLaunchArgument(
            'robot_type',
            default_value='turtlebot',
            description='Wybor robota: turtlebot lub ur5',
        ),
        DeclareLaunchArgument(
            'ur_type',
            default_value='ur5',
            description='Model robota UR (np. ur5 lub ur5e)',
        ),
        DeclareLaunchArgument(
            'ur_controller',
            default_value='joint_trajectory_controller',
            description='Nazwa kontrolera trajektorii UR5',
        ),

        turtlebot_launch,
        ur5_launch,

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
            parameters=[{
                'robot_type': robot_type,
                'image_height': 480,
                'ur_trajectory_topic': PathJoinSubstitution([
                    '/', ur_controller, 'joint_trajectory'
                ]),
            }],
        ),
    ])
