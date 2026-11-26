cmake_minimum_required(VERSION 3.16)
project(champ_base)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(champ_msgs REQUIRED)
find_package(visualization_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(trajectory_msgs REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(tf2 REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(urdf REQUIRED)
find_package(message_filters REQUIRED)

set(ROS_DEPENDENCIES
  rclcpp::rclcpp
  champ_msgs::champ_msgs
  visualization_msgs::visualization_msgs
  geometry_msgs::geometry_msgs
  sensor_msgs::sensor_msgs
  trajectory_msgs::trajectory_msgs
  nav_msgs::nav_msgs
  tf2::tf2
  tf2_ros::tf2_ros
  urdf::urdf
  message_filters::message_filters
)

include_directories(
  include
  ${CMAKE_CURRENT_SOURCE_DIR}/../champ/include
  ${CMAKE_CURRENT_SOURCE_DIR}/../champ/include/champ
)

install(DIRECTORY config
  DESTINATION share/${PROJECT_NAME}
)

add_library(quadruped_controller SHARED
  src/quadruped_controller.cpp
)
target_link_libraries(quadruped_controller PRIVATE ${ROS_DEPENDENCIES})

add_executable(quadruped_controller_node
  src/quadruped_controller_node.cpp
)
target_link_libraries(quadruped_controller_node
  quadruped_controller
  ${ROS_DEPENDENCIES}
)

add_library(message_relay SHARED
  src/message_relay.cpp
)
target_link_libraries(message_relay PRIVATE ${ROS_DEPENDENCIES})

add_executable(message_relay_node
  src/message_relay_node.cpp
)
target_link_libraries(message_relay_node
  message_relay
  ${ROS_DEPENDENCIES}
)

add_library(state_estimation SHARED
  src/state_estimation.cpp
)
target_link_libraries(state_estimation PRIVATE ${ROS_DEPENDENCIES})

add_executable(state_estimation_node
  src/state_estimation_node.cpp
)
target_link_libraries(state_estimation_node
  state_estimation
  ${ROS_DEPENDENCIES}
)

install(TARGETS
  quadruped_controller
  quadruped_controller_node
  message_relay
  message_relay_node
  state_estimation
  state_estimation_node
  ARCHIVE DESTINATION lib
  LIBRARY DESTINATION lib
  RUNTIME DESTINATION bin
)

install(TARGETS
  quadruped_controller_node
  message_relay_node
  state_estimation_node
  DESTINATION lib/${PROJECT_NAME}
)

ament_export_include_directories(include)
ament_export_dependencies(
  rclcpp
  champ_msgs
  visualization_msgs
  geometry_msgs
  sensor_msgs
  trajectory_msgs
  nav_msgs
  tf2
  tf2_ros
  urdf
  message_filters
)

ament_package()
