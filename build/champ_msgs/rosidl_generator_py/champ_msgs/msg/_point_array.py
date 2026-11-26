# generated from rosidl_generator_py/resource/_idl.py.em
# with input from champ_msgs:msg/PointArray.idl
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
    import champ_msgs.msg  # noqa: E402, I100, I201, I300


# Import statements for member types

import builtins  # noqa: E402, I100

import rosidl_parser.definition  # noqa: E402, I100


class Metaclass_PointArray(rosidl_pycommon.interface_base_classes.MessageTypeSupportMeta):
    """Metaclass of message 'PointArray'."""

    _CREATE_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_FROM_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _CONVERT_TO_PY: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _DESTROY_ROS_MESSAGE: typing.ClassVar[typing.Optional[PyCapsule]] = None
    _TYPE_SUPPORT: typing.ClassVar[typing.Optional[PyCapsule]] = None

    class PointArrayConstants(typing.TypedDict):
        pass

    __constants: PointArrayConstants = {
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
                'champ_msgs.msg.PointArray')
            logger.debug(
                'Failed to import needed modules for type support:\n' +
                traceback.format_exc())
        else:
            cls._CREATE_ROS_MESSAGE = module.create_ros_message_msg__msg__point_array
            cls._CONVERT_FROM_PY = module.convert_from_py_msg__msg__point_array
            cls._CONVERT_TO_PY = module.convert_to_py_msg__msg__point_array
            cls._TYPE_SUPPORT = module.type_support_msg__msg__point_array
            cls._DESTROY_ROS_MESSAGE = module.destroy_ros_message_msg__msg__point_array

            from champ_msgs.msg import Point
            if Point._TYPE_SUPPORT is None:
                Point.__import_type_support__()

    @classmethod
    def __prepare__(metacls, name: str, bases: tuple[type[typing.Any], ...], /, **kwds: typing.Any) -> collections.abc.MutableMapping[str, object]:
        # list constant names here so that they appear in the help text of
        # the message class under "Data and other attributes defined here:"
        # as well as populate each message instance
        return {
        }


class PointArray(rosidl_pycommon.interface_base_classes.BaseMessage, metaclass=Metaclass_PointArray):
    """Message class 'PointArray'."""

    __slots__ = [
        '_lf',
        '_rf',
        '_lh',
        '_rh',
        '_check_fields',
    ]

    _fields_and_field_types: dict[str, str] = {
        'lf': 'champ_msgs/Point',
        'rf': 'champ_msgs/Point',
        'lh': 'champ_msgs/Point',
        'rh': 'champ_msgs/Point',
    }

    # This attribute is used to store an rosidl_parser.definition variable
    # related to the data type of each of the components the message.
    SLOT_TYPES: tuple[rosidl_parser.definition.AbstractType, ...] = (
        rosidl_parser.definition.NamespacedType(['champ_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['champ_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['champ_msgs', 'msg'], 'Point'),  # noqa: E501
        rosidl_parser.definition.NamespacedType(['champ_msgs', 'msg'], 'Point'),  # noqa: E501
    )

    def __init__(self, *,
                 lf: typing.Optional[champ_msgs.msg.Point] = None,  # noqa: E501
                 rf: typing.Optional[champ_msgs.msg.Point] = None,  # noqa: E501
                 lh: typing.Optional[champ_msgs.msg.Point] = None,  # noqa: E501
                 rh: typing.Optional[champ_msgs.msg.Point] = None,  # noqa: E501
                 check_fields: typing.Optional[bool] = None) -> None:
        if check_fields is not None:
            self._check_fields = check_fields
        else:
            self._check_fields = ros_python_check_fields == '1'
        from champ_msgs.msg import Point
        self.lf = lf if lf is not None else Point()
        from champ_msgs.msg import Point
        self.rf = rf if rf is not None else Point()
        from champ_msgs.msg import Point
        self.lh = lh if lh is not None else Point()
        from champ_msgs.msg import Point
        self.rh = rh if rh is not None else Point()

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
        if not isinstance(other, PointArray):
            return False
        if self.lf != other.lf:
            return False
        if self.rf != other.rf:
            return False
        if self.lh != other.lh:
            return False
        if self.rh != other.rh:
            return False
        return True

    @classmethod
    def get_fields_and_field_types(cls) -> dict[str, str]:
        from copy import copy
        return copy(cls._fields_and_field_types)

    @builtins.property
    def lf(self) -> champ_msgs.msg.Point:
        """Message field 'lf'."""
        return self._lf

    @lf.setter
    def lf(self, value: champ_msgs.msg.Point) -> None:
        from champ_msgs.msg import Point

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Point), \
                    "The 'lf' field must be a sub message of type 'Point'"

        self._lf = value

    @builtins.property
    def rf(self) -> champ_msgs.msg.Point:
        """Message field 'rf'."""
        return self._rf

    @rf.setter
    def rf(self, value: champ_msgs.msg.Point) -> None:
        from champ_msgs.msg import Point

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Point), \
                    "The 'rf' field must be a sub message of type 'Point'"

        self._rf = value

    @builtins.property
    def lh(self) -> champ_msgs.msg.Point:
        """Message field 'lh'."""
        return self._lh

    @lh.setter
    def lh(self, value: champ_msgs.msg.Point) -> None:
        from champ_msgs.msg import Point

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Point), \
                    "The 'lh' field must be a sub message of type 'Point'"

        self._lh = value

    @builtins.property
    def rh(self) -> champ_msgs.msg.Point:
        """Message field 'rh'."""
        return self._rh

    @rh.setter
    def rh(self, value: champ_msgs.msg.Point) -> None:
        from champ_msgs.msg import Point

        if self._check_fields:
            if False:  # Done for templating alignment
                pass
            else:
                assert \
                    isinstance(value, Point), \
                    "The 'rh' field must be a sub message of type 'Point'"

        self._rh = value
