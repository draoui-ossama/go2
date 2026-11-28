source install/setup.bash
ros2 launch unitree_go2_sim unitree_go2_launch.py \
  command_interface:=position \
  rviz:=true gui:=true \
  disable_camera:=true \
  disable_d455:=true \
  disable_lidar_l1:=false \
  disable_velodyne_lidar:=true
