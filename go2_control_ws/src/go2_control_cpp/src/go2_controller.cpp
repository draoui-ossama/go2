
#include <chrono>
#include <memory>
#include <string>
#include <functional>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"

using namespace std::chrono_literals;

class Go2Controller : public rclcpp::Node
{
public:
    Go2Controller() : Node("go2_controller")
    {
        publisher_ =
            this->create_publisher<geometry_msgs::msg::Twist>(
                "/cmd_vel", 10);

        timer_ = this->create_wall_timer(
            50ms,
            std::bind(&Go2Controller::publish_command, this));

        RCLCPP_INFO(
            this->get_logger(),
            "Go2 C++ controller started");
    }

private:
    void publish_command()
    {
        auto msg = geometry_msgs::msg::Twist();

        // Forward velocity (m/s)
        msg.linear.x = -5;

        // Lateral velocity (m/s)
        msg.linear.y = 0.0;

        // Rotation velocity (rad/s)
        msg.angular.z = 0.0;

        publisher_->publish(msg);
    }

    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr
        publisher_;

    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);

    rclcpp::spin(
        std::make_shared<Go2Controller>());

    rclcpp::shutdown();

    return 0;
}
