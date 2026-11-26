// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from champ_msgs:msg/PID.idl
// generated code does not contain a copyright notice

// IWYU pragma: private, include "champ_msgs/msg/pid.hpp"


#ifndef CHAMP_MSGS__MSG__DETAIL__PID__TRAITS_HPP_
#define CHAMP_MSGS__MSG__DETAIL__PID__TRAITS_HPP_

#include <stdint.h>

#include <array>
#include <cstddef>
#include <sstream>
#include <string>
#include <string_view>
#include <tuple>
#include <type_traits>
#include <utility>

#include "champ_msgs/msg/detail/pid__struct.hpp"
#include "rosidl_runtime_cpp/buffer__traits.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace champ_msgs
{

namespace msg
{

inline void to_flow_style_yaml(
  const PID & msg,
  std::ostream & out)
{
  out << "{";
  // member: p
  {
    out << "p: ";
    rosidl_generator_traits::value_to_yaml(msg.p, out);
    out << ", ";
  }

  // member: d
  {
    out << "d: ";
    rosidl_generator_traits::value_to_yaml(msg.d, out);
    out << ", ";
  }

  // member: i
  {
    out << "i: ";
    rosidl_generator_traits::value_to_yaml(msg.i, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const PID & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: p
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "p: ";
    rosidl_generator_traits::value_to_yaml(msg.p, out);
    out << "\n";
  }

  // member: d
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "d: ";
    rosidl_generator_traits::value_to_yaml(msg.d, out);
    out << "\n";
  }

  // member: i
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "i: ";
    rosidl_generator_traits::value_to_yaml(msg.i, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const PID & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

template<typename T, std::enable_if_t<std::is_same_v<std::decay_t<T>, champ_msgs::msg::PID>, int> = 0>
constexpr auto as_tuple_ref(T && msg)
{
  return std::forward_as_tuple(
    std::forward<T>(msg).p,
    std::forward<T>(msg).d,
    std::forward<T>(msg).i);
}

}  // namespace msg

}  // namespace champ_msgs

namespace rosidl_generator_traits
{

template<>
constexpr const char * data_type<champ_msgs::msg::PID>()
{
  return "champ_msgs::msg::PID";
}

template<>
constexpr const char * name<champ_msgs::msg::PID>()
{
  return "champ_msgs/msg/PID";
}

template<>
struct has_fixed_size<champ_msgs::msg::PID>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<champ_msgs::msg::PID>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<champ_msgs::msg::PID>
  : std::true_type {};

template<>
struct MessageTraits<champ_msgs::msg::PID>
{
  static constexpr std::size_t member_count = 3;
  static constexpr std::array<std::string_view, member_count> member_names = {
    "p",
    "d",
    "i",
  };
};

}  // namespace rosidl_generator_traits

#endif  // CHAMP_MSGS__MSG__DETAIL__PID__TRAITS_HPP_
