"""
steering_wheel.py
-----------------
Steering wheel settings management.\n
NOTE: Useless for Moza Racing ES wheel.
"""

import ctypes
from ctypes import c_int, c_char_p, c_void_p, Structure, byref, cast, POINTER
from typing import List, Tuple, Dict

from .enum_code import ErrorCode
from .core import _lib


# getSteeringWheelShiftIndicatorBrightness_C
_lib.getSteeringWheelShiftIndicatorBrightness_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelShiftIndicatorBrightness_C.restype = c_int


def get_shift_indicator_brightness() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelShiftIndicatorBrightness_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelClutchPaddleAxisMode_C
_lib.getSteeringWheelClutchPaddleAxisMode_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelClutchPaddleAxisMode_C.restype = c_int


def get_clutch_paddle_axis_mode() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelClutchPaddleAxisMode_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelClutchPaddleCombinePos_C
_lib.getSteeringWheelClutchPaddleCombinePos_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelClutchPaddleCombinePos_C.restype = c_int


def get_clutch_paddle_combine_pos() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelClutchPaddleCombinePos_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelKnobMode_C
_lib.getSteeringWheelKnobMode_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelKnobMode_C.restype = c_int


def get_knob_mode() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelKnobMode_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelJoystickHatswitchMode_C
_lib.getSteeringWheelJoystickHatswitchMode_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelJoystickHatswitchMode_C.restype = c_int


def get_joystick_hatswitch_mode() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelJoystickHatswitchMode_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelShiftIndicatorSwitch_C
_lib.getSteeringWheelShiftIndicatorSwitch_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelShiftIndicatorSwitch_C.restype = c_int


def get_shift_indicator_switch() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelShiftIndicatorSwitch_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelShiftIndicatorMode_C
_lib.getSteeringWheelShiftIndicatorMode_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelShiftIndicatorMode_C.restype = c_int


def get_shift_indicator_mode() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelShiftIndicatorMode_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelShiftIndicatorColor_C
_lib.getSteeringWheelShiftIndicatorColor_C.argtypes = [POINTER(c_int), POINTER(c_int)]
_lib.getSteeringWheelShiftIndicatorColor_C.restype = POINTER(c_int)
_lib.freeCStringArray_C.argtypes = [POINTER(c_int)]
_lib.freeCStringArray_C.restype = None


def get_shift_indicator_color() -> Tuple[List[str], ErrorCode]:
    param_1 = (c_int * 4)()
    err = c_int(0)

    _lib.getSteeringWheelShiftIndicatorColor_C(param_1, byref(err))

    count = param_1[0]
    ptr_array = param_1[2]

    colors: List[str] = []
    if count > 0 and ptr_array:
        arr_type = POINTER(c_char_p * count)
        c_array = cast(ptr_array, arr_type).contents
        for i in range(count):
            raw = c_array[i]
            colors.append(raw.decode("utf-8", errors="replace") if raw else "")
    _lib.freeCStringArray_C(param_1)

    return colors, ErrorCode(err.value)


# getSteeringWheelShiftIndicatorLightRpm_C
_lib.getSteeringWheelShiftIndicatorLightRpm_C.argtypes = [
    POINTER(c_int),
    POINTER(c_int),
]
_lib.getSteeringWheelShiftIndicatorLightRpm_C.restype = POINTER(c_int)
_lib.freeIntArray_C.argtypes = [POINTER(c_int)]
_lib.freeIntArray_C.restype = None


def get_shift_indicator_light_rpm() -> Tuple[List[int], ErrorCode]:
    param_1 = (c_int * 3)()
    err = c_int(0)

    _lib.getSteeringWheelShiftIndicatorLightRpm_C(param_1, byref(err))

    count = param_1[0]
    ptr_array = param_1[1]

    values: List[int] = []
    if count > 0 and ptr_array:
        arr_type = POINTER(c_int * count)
        c_array = cast(ptr_array, arr_type).contents
        values = list(c_array)
    _lib.freeIntArray_C(param_1)

    return values, ErrorCode(err.value)


# getSteeringWheelSpeedUnit_C
_lib.getSteeringWheelSpeedUnit_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelSpeedUnit_C.restype = c_int


def get_speed_unit() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelSpeedUnit_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelTemperatureUnit_C
_lib.getSteeringWheelTemperatureUnit_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelTemperatureUnit_C.restype = c_int


def get_temperature_unit() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelTemperatureUnit_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelScreenBrightness_C
_lib.getSteeringWheelScreenBrightness_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelScreenBrightness_C.restype = c_int


def get_screen_brightness() -> Tuple[int, ErrorCode]:
    err = c_int(0)
    res = _lib.getSteeringWheelScreenBrightness_C(byref(err))
    return res, ErrorCode(err.value)


# getSteeringWheelScreenUIList_C
_lib.getSteeringWheelScreenUIList_C.argtypes = [POINTER(c_int), POINTER(c_int)]
_lib.getSteeringWheelScreenUIList_C.restype = POINTER(c_int)
_lib.freeStringIntMap_C.argtypes = [POINTER(c_int)]
_lib.freeStringIntMap_C.restype = None


def get_screen_ui_list() -> Tuple[Dict[int, str], ErrorCode]:
    param_1 = (c_int * 4)()
    err = c_int(0)

    _lib.getSteeringWheelScreenUIList_C(param_1, byref(err))

    count = param_1[0]
    ptr_array = param_1[2]

    result: Dict[int, str] = {}
    if count > 0 and ptr_array:
        for i in range(count):
            base = ptr_array + i * 16
            key = cast(base, POINTER(c_int)).contents.value
            str_ptr = cast(ptr_array + i * 16 + 8, POINTER(c_char_p)).contents.value
            value = str_ptr.decode("utf-8", errors="replace") if str_ptr else ""
            result[key] = value
    _lib.freeStringIntMap_C(param_1)

    return result, ErrorCode(err.value)


# getSteeringWheelScreenCurrentUI_C
_lib.getSteeringWheelScreenCurrentUI_C.argtypes = [POINTER(c_int)]
_lib.getSteeringWheelScreenCurrentUI_C.restype = c_int


def get_screen_current_ui() -> Tuple[int, ErrorCode]:
    err: c_int = c_int(0)
    val: int = _lib.getSteeringWheelScreenCurrentUI_C(byref(err))
    return val, ErrorCode(err.value)


# setSteeringWheelShiftIndicatorBrightness_C
_lib.setSteeringWheelShiftIndicatorBrightness_C.argtypes = [c_int]
_lib.setSteeringWheelShiftIndicatorBrightness_C.restype = c_int


def set_shift_indicator_brightness(v: int) -> ErrorCode:
    """
    Set the steering wheel indicator brightness.

    Parameters
    ----------
    v : int
        Brightness value, effective range 0-100.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelShiftIndicatorBrightness_C(v))


# setSteeringWheelClutchPaddleAxisMode_C
_lib.setSteeringWheelClutchPaddleAxisMode_C.argtypes = [c_int]
_lib.setSteeringWheelClutchPaddleAxisMode_C.restype = c_int


def set_clutch_paddle_axis_mode(v: int) -> ErrorCode:
    """
    Set the steering wheel's clutch paddle axis mode.

    Parameters
    ----------
    v : int
        Steering wheel clutch mode, effective range 1-3.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelClutchPaddleAxisMode_C(v))


# setSteeringWheelClutchPaddleCombinePos_C
_lib.setSteeringWheelClutchPaddleCombinePos_C.argtypes = [c_int]
_lib.setSteeringWheelClutchPaddleCombinePos_C.restype = c_int


def set_clutch_paddle_combine_pos(v: int) -> ErrorCode:
    """
    Set the clutch paddle combination value of the steering wheel.

    Parameters
    ----------
    v : int
        Combination value, effective range 0-100.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelClutchPaddleCombinePos_C(v))


# setSteeringWheelKnobMode_C
_lib.setSteeringWheelKnobMode_C.argtypes = [c_int]
_lib.setSteeringWheelKnobMode_C.restype = c_int


def set_knob_mode(v: int) -> ErrorCode:
    """
    Set the steering wheel's band knob mode.

    Parameters
    ----------
    v : int
        Knob mode identifier, effective range 0-1.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelKnobMode_C(v))


# setSteeringWheelJoystickHatswitchMode_C
_lib.setSteeringWheelJoystickHatswitchMode_C.argtypes = [c_int]
_lib.setSteeringWheelJoystickHatswitchMode_C.restype = c_int


def set_joystick_hatswitch_mode(v: int) -> ErrorCode:
    """
    Set the rocker (hat switch) mode for the steering wheel.

    Parameters
    ----------
    v : int
        Hat switch mode identifier, effective range 0-1.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelJoystickHatswitchMode_C(v))


# setSteeringWheelShiftIndicatorSwitch_C
_lib.setSteeringWheelShiftIndicatorSwitch_C.argtypes = [c_int]
_lib.setSteeringWheelShiftIndicatorSwitch_C.restype = c_int


def set_shift_indicator_switch(v: int) -> ErrorCode:
    """
    Set the steering wheel shift indicator switch mode.

    Parameters
    ----------
    v : int
        Switch mode identifier, effective range 0-1.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelShiftIndicatorSwitch_C(v))


# setSteeringWheelShiftIndicatorMode_C
_lib.setSteeringWheelShiftIndicatorMode_C.argtypes = [c_int]
_lib.setSteeringWheelShiftIndicatorMode_C.restype = c_int


def set_shift_indicator_mode(v: int) -> ErrorCode:
    return ErrorCode(_lib.setSteeringWheelShiftIndicatorMode_C(v))


# setSteeringWheelShiftIndicatorColor_C
_lib.setSteeringWheelShiftIndicatorColor_C.argtypes = [POINTER(c_int)]
_lib.setSteeringWheelShiftIndicatorColor_C.restype = None


class _CStringArray(Structure):
    # Layout must match: int count; int reserved; void* data; int reserved2;
    _fields_ = [
        ("count", c_int),
        ("reserved", c_int),
        ("data", c_void_p),
        ("reserved2", c_int),
    ]


# Wrapper that builds the expected [count, reserved, ptr-to-char*, reserved2] layout
def set_shift_indicator_color(colors: List[str]) -> ErrorCode:
    """
    Set the steering wheel shift indicator colors.

    Parameters
    ----------
    colors : List[str]
        A list of color strings (e.g., hex codes like "#FF0000") that define
        the shift indicator light colors. The order of the list corresponds
        to the sequence of indicator lights on the steering wheel.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure of the operation.
    """
    # Build a contiguous array of char*; DLL only reads it, so ctypes-managed memory is fine
    cbufs = [ctypes.create_string_buffer(s.encode("utf-8")) for s in colors]
    arr_type = c_char_p * len(cbufs)
    arr = arr_type(*(cast(b, c_char_p) for b in cbufs))

    param = _CStringArray()
    param.count = len(cbufs)
    param.reserved = 0
    param.data = cast(arr, c_void_p)
    param.reserved2 = 0

    _lib.setSteeringWheelShiftIndicatorColor_C(cast(byref(param), POINTER(c_int)))
    return ErrorCode.NORMAL


# setSteeringWheelShiftIndicatorLightRpm_C
_lib.setSteeringWheelShiftIndicatorLightRpm_C.argtypes = [POINTER(c_int)]
_lib.setSteeringWheelShiftIndicatorLightRpm_C.restype = c_int


class _PackedIntArray(Structure):
    # Packed to 4-byte alignment so the pointer sits at offset 4 (param_1 + 1)
    _pack_ = 4
    _fields_ = [
        ("count", c_int),  # at offset 0
        ("data", c_void_p),  # at offset 4
        ("reserved", c_int),  # at offset 12 (not used, keeps 16-byte size)
    ]


def set_shift_indicator_light_rpm(values: List[int]) -> ErrorCode:
    """
    Set the steering wheel's indicator speed indication percentages.

    Parameters
    ----------
    values : List[int]
        List of integer percentages for the shift indicator lights.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    # Build a contiguous C array of ints; DLL reads and copies it
    count = len(values)
    arr_type = c_int * count
    arr = arr_type(*values)

    param = _PackedIntArray()
    param.count = count
    param.data = cast(arr, c_void_p)
    param.reserved = 0

    # Pass the packed struct as int* so offsets match the DLL’s expectations
    err_code = _lib.setSteeringWheelShiftIndicatorLightRpm_C(
        cast(byref(param), POINTER(c_int))
    )
    return ErrorCode(err_code)


# setSteeringWheelSpeedUnit_C
_lib.setSteeringWheelSpeedUnit_C.argtypes = [c_int]
_lib.setSteeringWheelSpeedUnit_C.restype = c_int


def set_speed_unit(v: int) -> ErrorCode:
    """
    Set the speed unit of the display.

    Parameters
    ----------
    v : int
        Speed unit identifier (e.g., 0 = km/h, 1 = mph).

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelSpeedUnit_C(v))


# setSteeringWheelTemperatureUnit_C
_lib.setSteeringWheelTemperatureUnit_C.argtypes = [c_int]
_lib.setSteeringWheelTemperatureUnit_C.restype = c_int


def set_temperature_unit(v: int) -> ErrorCode:
    """
    Set the temperature unit of the display.

    Parameters
    ----------
    v : int
        Temperature unit identifier (e.g., 0 = °C, 1 = °F).

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelTemperatureUnit_C(v))


# setSteeringWheelScreenBrightness_C
_lib.setSteeringWheelScreenBrightness_C.argtypes = [c_int]
_lib.setSteeringWheelScreenBrightness_C.restype = c_int


def set_screen_brightness(v: int) -> ErrorCode:
    """
    Set the screen brightness of the display.

    Parameters
    ----------
    v : int
        Brightness value, effective range 0-100.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelScreenBrightness_C(v))


# setSteeringWheelScreenCurrentUI_C
_lib.setSteeringWheelScreenCurrentUI_C.argtypes = [c_int]
_lib.setSteeringWheelScreenCurrentUI_C.restype = c_int


def set_screen_current_ui(v: int) -> ErrorCode:
    """
    Set the current UI of the steering wheel display.

    Parameters
    ----------
    v : int
        Identifier of the current UI to set.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setSteeringWheelScreenCurrentUI_C(v))
