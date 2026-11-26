# generated from rosidl_generator_py/resource/_idl.py.em
# with input from champ_msgs:msg/Imu.idl
# generated code does not contain a copyright notice

from __future__ import annotations

import collections.abc
import os
import typing

import rosidl_pycommon.interface_base_classes

if typing.TYPE_CHECKING:
    from ctypes import Structure

    class PyCapsule(Structure):
        pass  # don't need to define the full structure


# This is being done at the module level and not on the instance level to avoid looking
# for the same variable multiple times on each instance. This variable is not supposed to
# change during runtime so it makes sense to only look for it once.
ros_python_check_fields = os.getenv('ROS_PYTHON_CHECK_FIELDS', default='')


if typing.TYPE_CHECKING:
    import geometry_msgs.msg  # noqa: E402, I100, I201, I300


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_Imu(rosidl_pycommon.interface_base_classes.MessageTypeSupportMeta):
    """Metaclass of message 'Imu'."""

    _CREATE_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_FROM_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_TO_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _DESTROY_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _TYPE_SUPPORT: typing.ClassVar[typing.Optional[PyCapsule]] = None

    class ImuConstants(typing.TypedDict):
        pass

    __constants: ImuConstants = {
    }

    @classmethod
    def __import_type_support__(cls) -> None:
        try:
            from rosidl_generator_py import import_type_support  # type: ignore[attr-defined]
            module = import_type_support('champ_msgs')
        except ImportError:
            import logging
            import traceback
            logger = logging.getLogger(
                'champ_msgs.msg.Imu')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__imu
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__imu
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__imu
            cls._TYPE_SUPPORT = module.type_support_msg__msg__imu
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__imu

            from geometry_msgs.msg import Quaternion
            if Quaternion._TYPE_SUPPORT is None:
                Quaternion.__import_type_support__()

            from geometry_msgs.msg import Vector3
            if Vector3._TYPE_SUPPORT is None:
                Vector3.__import_type_support__()

    @classmethod
    def __prepare__(metacls, name: str, bases: tuple[type[typing.Any], ...], /, **kwds: typing.Any) -> collections.abc.MutableMapping[str, object]:
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class Imu(rosidl_pycommon.interface_base_classes.BaseMessage, metaclass=Metaclass_Imu):
    """Message class 'Imu'."""

    __slots__ = [
        '_orientation',
        '_linear_acceleration',
        '_angular_velocity',
        '_magnetic_field',
        '_check_fields',
    ]

    _fields_and_field_types: dict[str, str] = {
        'orientation': 'geometry_msgs/Quaternion',
        'linear_acceleration': 'geometry_msgs/Vector3',
        'angular_velocity': 'geometry_msgs/Vector3',
        'magnetic_field': 'geometry_msgs/Vector3',
    }

    # This attribute is used to store an rosidl_parser.definition variable
    # related to the data type of each of the components the message.
    SLOT_TYPES: tuple[rosidl_parser.definition.AbstractType, ...] = (
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Quaternion'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['geometry_msgs', 'msg'], 'Vector3'),  # noqa: E501
    )

    def __init__(self, *,
                 orientation: typing.Optional[geometry_msgs.msg.Quaternion] = None,  # noqa: E501
                 linear_acceleration: typing.Optional[geometry_msgs.msg.Vector3] = None,  # noqa: E501
                 angular_velocity: typing.Optional[geometry_msgs.msg.Vector3] = None,  # noqa: E501
                 magnetic_field: typing.Optional[geometry_msgs.msg.Vector3] = None,  # noqa: E501
                 check_fields: typing.Optional[bool] = None) -> None:
        if check_fields is not None:
            self._check_fields = check_fields
        else:
            self._check_fields = ros_python_check_fields == '1'
        from geometry_msgs.msg import Quaternion
        self.orientation = orientation if orientation is not None else Quaternion()
        from geometry_msgs.msg import Vector3
        self.linear_acceleration = linear_acceleration if linear_acceleration is not None else Vector3()
        from geometry_msgs.msg import Vector3
        self.angular_velocity = angular_velocity if angular_velocity is not None else Vector3()
        from geometry_msgs.msg import Vector3
        self.magnetic_field = magnetic_field if magnetic_field is not None else Vector3()

    def __repr__(self) -> str:
        typename = self.__class__.__module__.split('.')
        typename.pop()
        typename.append(self.__class__.__name__)
        args: list[str] = []
        for s, t in zip(self.get_fields_and_field_types().keys(), self.SLOT_TYPES):
            field = getattr(self, s)
            fieldstr = repr(field)
            # We use Python array type for fields that can be directly stored
            # in them, and "normal" sequences for everything else.  If it is
            # a type that we store in an array, strip off the 'array' portion.
            if (
                isinstance(t, rosidl_parser.definition.AbstractSequence) and
                isinstance(t.value_type, rosidl_parser.definition.BasicType) and
                t.value_type.typename in ['float', 'double', 'int8', 'uint8', 'int16', 'uint16', 'int32', 'uint32', 'int64', 'uint64']
            ):
                if len(field) == 0:
                    fieldstr = '[]'
                else:
                    from rosidl_buffer import Buffer as _RosidlBuffer
                    if not isinstance(field, _RosidlBuffer):
                        if self._check_fields:
                            assert fieldstr.startswith('array(')
                        prefix = "array('X', "
                        suffix = ')'
                        fieldstr = fieldstr[len(prefix):-len(suffix)]
            args.append(s + '=' + fieldstr)
        return '%s(%s)' % ('.'.join(typename), ', '.join(args))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Imu):
            return False
        if self.orientation != other.orientation:
            return False
        if self.linear_acceleration != other.linear_acceleration:
            return False
        if self.angular_velocity != other.angular_velocity:
            return False
        if self.magnetic_field != other.magnetic_field:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls) -> dict[str, str]:
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def orientation(self) -> geometry_msgs.msg.Quaternion:
        """Message field 'orientation'."""
        return self._orientation

    @orientation.setter
    def orientation(self, value: geometry_msgs.msg.Quaternion) -> None:
        from geometry_msgs.msg import Quaternion

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Quaternion), \
                    "The 'orientation' field must be a sub message of type 'Quaternion'"

        self._orientation = value

    @builtins.property
    def linear_acceleration(self) -> geometry_msgs.msg.Vector3:
        """Message field 'linear_acceleration'."""
        return self._linear_acceleration

    @linear_acceleration.setter
    def linear_acceleration(self, value: geometry_msgs.msg.Vector3) -> None:
        from geometry_msgs.msg import Vector3

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Vector3), \
                    "The 'linear_acceleration' field must be a sub message of type 'Vector3'"

        self._linear_acceleration = value

    @builtins.property
    def angular_velocity(self) -> geometry_msgs.msg.Vector3:
        """Message field 'angular_velocity'."""
        return self._angular_velocity

    @angular_velocity.setter
    def angular_velocity(self, value: geometry_msgs.msg.Vector3) -> None:
        from geometry_msgs.msg import Vector3

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Vector3), \
                    "The 'angular_velocity' field must be a sub message of type 'Vector3'"

        self._angular_velocity = value

    @builtins.property
    def magnetic_field(self) -> geometry_msgs.msg.Vector3:
        """Message field 'magnetic_field'."""
        return self._magnetic_field

    @magnetic_field.setter
    def magnetic_field(self, value: geometry_msgs.msg.Vector3) -> None:
        from geometry_msgs.msg import Vector3

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Vector3), \
                    "The 'magnetic_field' field must be a sub message of type 'Vector3'"

        self._magnetic_field = value
