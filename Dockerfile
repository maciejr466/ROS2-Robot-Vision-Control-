FROM ros:jazzy

RUN apt-get update && apt-get install -y \
    ros-jazzy-cv-bridge \
    ros-jazzy-image-tools \
    python3-opencv \
    ros-jazzy-ur-robot-driver \
    ros-jazzy-ur-description \
    ros-jazzy-rviz2 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /ros2_ws

COPY . src/robot_vision_control

RUN . /opt/ros/jazzy/setup.sh && colcon build


