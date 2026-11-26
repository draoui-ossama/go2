
cmake_minimum_required(VERSION 3.20)
project(go2_control_cpp)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

add_compile_options(-Wall -Wextra -Wpedantic)

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)

add_executable(go2_controller
  src/go2_controller.cpp
)

target_link_libraries(go2_controller
  PRIVATE
    rclcpp::rclcpp
    geometry_msgs::geometry_msgs
)

install(TARGETS go2_controller
  DESTINATION lib/${PROJECT_NAME}
)

ament_package()
