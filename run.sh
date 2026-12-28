#!/bin/bash
set -e
cd "$(dirname "$0")"

sudo docker build -t robot_vision .

xhost +local:root

sudo docker run -it --rm --name robot \
    -e DISPLAY=$DISPLAY \
    -e QT_X11_NO_MITSHM=1 \
    -v /tmp/.X11-unix:/tmp/.X11-unix \
    robot_vision \
    bash -c "source install/setup.bash && ros2 launch robot_vision_control robot.launch.py"
