// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from champ_msgs:msg/Joints.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "champ_msgs/msg/joints.hpp"


#ifndef CHAMP_MSGS__MSG__DETAIL__JOINTS__TRAITS_HPP_
#define CHAMP_MSGS__MSG__DETAIL__JOINTS__TRAITS_HPP_

#include <stdint.h>

#include <array>
#include <cstddef>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <type_traits>
#include <utility>

#include "champ_msgs/msg/detail/joints__struct.hpp"
#include "rosidl_runtime_cpp/buffer__traits.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace champ_msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const Joints & msg,
  std::ostream & out)
{
  out << "{";
  // member: position
  {
    if (msg.position.size() == 0) {
      out << "position: []";
    } else {
      out << "position: [";
      size_t pending_items = msg.position.size();
      for (auto item : msg.position) {
        rosidl_generator_traits::value_to_yaml(item, out);
        if (--pending_items > 0) {
          out << ", ";
        }
      }
      out << "]";
    }
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const Joints & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: position
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    if (msg.position.size() == 0) {
      out << "position: []\n";
    } else {
      out << "position:\n";
      for (auto item : msg.position) {
        if (indentation > 0) {
          out << std::string(indentation, ' ');
        }
        out << "- ";
        rosidl_generator_traits::value_to_yaml(item, out);
        out << "\n";
      }
    }
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const Joints & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, champ_msgs::msg::Joints>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(std::forward<T>(msg).position);
}

}  // namespace msg

}  // namespace champ_msgs

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<champ_msgs::msg::Joints>()
{
  return "champ_msgs::msg::Joints";
}

template<>
constexpr const char * name<champ_msgs::msg::Joints>()
{
  return "champ_msgs/msg/Joints";
}

template<>
struct has_fixed_size<champ_msgs::msg::Joints>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<champ_msgs::msg::Joints>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<champ_msgs::msg::Joints>
  : std::true_type {};

template<>
struct MessageTraits<champ_msgs::msg::Joints>
{
  static constexpr std::size_t member_count = 1;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "position",
  };
};

}  // namespace rosidl_generator_traits

#endif  // CHAMP_MSGS__MSG__DETAIL__JOINTS__TRAITS_HPP_
