FROM ros:jazzy

RUN apt-get update && apt-get install -y \
    ros-jazzy-cv-bridge \
    ros-jazzy-image-tools \
    python3-opencv

WORKDIR /ros2_ws

COPY . src/robot_vision_control

RUN . /opt/ros/jazzy/setup.sh && colcon build
