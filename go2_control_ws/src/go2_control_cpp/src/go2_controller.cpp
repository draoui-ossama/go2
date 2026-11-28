
#include <chrono>
#include <memory>
#include <string>
#include <functional>
#include "rclcpp/rclcpp.hpp"
#include "geometry_msgs/msg/twist.hpp"
#include "go2_control_cpp/readkey.hpp"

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
        char key;
        while (true) {
            // msg.linear.x = 0;
            // msg.angular.z = 0;
            // publisher_->publish(msg);
            key = readkey();
            if (key == 'q') break;
            switch (key) {
                case 'w':
                    if (msg.linear.x <0){
                        msg.linear.x = 0.3;
                    }
                    else {
                        msg.linear.x += 0.3;
                    }
                break;
                case 'z':
                 if (msg.linear.x >0){
                        msg.linear.x = -0.3;
                    }
                    else {
                        msg.linear.x -= 0.3;
                    }
                break;
                case 'a':
                 if (msg.angular.z <0){
                        msg.angular.z = 0.3;
                    }
                    else {
                        msg.angular.z += 0.3;
                    }
                break;
                case 'd':
                 if (msg.angular.z >0){
                        msg.angular.z = -0.3;
                    }
                    else {
                        msg.angular.z -= 0.3;
                    }
                break;
                case 's':
                    msg.linear.x = 0;
                    msg.angular.z = 0;
                break;
            }
            std::cout << "lx" << msg.linear.x <<std::endl;
            std::cout << "az" << msg.angular.z <<std::endl;
            publisher_->publish(msg);
            
        };
    }

    rclcpp::Publisher<geometry_msgs::msg::Twist>::SharedPtr
        publisher_;

    rclcpp::TimerBase::SharedPtr timer_;
};

int main(int argc, char * argv[])
{
    rclcpp::init(argc, argv);

    rclcpp::spin(std::make_shared<Go2Controller>());

    rclcpp::shutdown();

    return 0;
}
