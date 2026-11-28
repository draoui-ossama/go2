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
  src/readkey.cpp
)
target_link_libraries(go2_controller
  PRIVATE
    rclcpp::rclcpp
    geometry_msgs::geometry_msgs
)
target_include_directories(go2_controller
  PRIVATE 
  include
)

install(TARGETS go2_controller
  DESTINATION lib/${PROJECT_NAME}
)
install(DIRECTORY include/
  DESTINATION include
)

ament_package()