cmake_minimum_required(VERSION 3.16)
project(unitree_application)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(champ_msgs REQUIRED)
find_package(ros_gz_interfaces REQUIRED)

add_executable(foot_contacts_bridge
  src/foot_contacts_bridge.cpp
)

target_link_libraries(foot_contacts_bridge
  PUBLIC
    rclcpp::rclcpp
    champ_msgs::champ_msgs__rosidl_typesupport_cpp
    ros_gz_interfaces::ros_gz_interfaces__rosidl_typesupport_cpp
)

install(TARGETS foot_contacts_bridge
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
