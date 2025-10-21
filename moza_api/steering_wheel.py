import ctypes
from typing import Dict, List, Optional, Tuple
from .core import _lib as moza

def _call_with_err_int(func, *args) -> Tuple[int, int]:
    """
    Call SDK getter functions that return int and take ERRORCODE* as the last arg.
    Returns (value, err_code).
    """
    err = ctypes.c_int(0)
    value = func(*args, ctypes.byref(err))
    # value is c_int-compatible restype; ensure Python int
    return int(value), int(err.value)

def _call_setter_int(func, v: int) -> int:
    """
    Call SDK setter functions that take an int and return ERRORCODE.
    Returns err_code.
    """
    return int(func(int(v)))


# ---------- ctypes signatures (ints) ----------
moza.getSteeringWheelShiftIndicatorBrightness_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelShiftIndicatorBrightness_C.restype = ctypes.c_int

moza.getSteeringWheelClutchPaddleAxisMode_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelClutchPaddleAxisMode_C.restype = ctypes.c_int

moza.getSteeringWheelClutchPaddleCombinePos_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelClutchPaddleCombinePos_C.restype = ctypes.c_int

moza.getSteeringWheelKnobMode_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelKnobMode_C.restype = ctypes.c_int

moza.getSteeringWheelJoystickHatswitchMode_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelJoystickHatswitchMode_C.restype = ctypes.c_int

moza.getSteeringWheelShiftIndicatorSwitch_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelShiftIndicatorSwitch_C.restype = ctypes.c_int

moza.getSteeringWheelShiftIndicatorMode_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelShiftIndicatorMode_C.restype = ctypes.c_int

moza.getSteeringWheelSpeedUnit_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelSpeedUnit_C.restype = ctypes.c_int

moza.getSteeringWheelTemperatureUnit_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelTemperatureUnit_C.restype = ctypes.c_int

moza.getSteeringWheelScreenBrightness_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelScreenBrightness_C.restype = ctypes.c_int

moza.getSteeringWheelScreenCurrentUI_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelScreenCurrentUI_C.restype = ctypes.c_int

# STL-возвраты пока как opaque pointers
moza.getSteeringWheelShiftIndicatorColor_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelShiftIndicatorColor_C.restype = ctypes.c_void_p

moza.getSteeringWheelShiftIndicatorLightRpm_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelShiftIndicatorLightRpm_C.restype = ctypes.c_void_p

moza.getSteeringWheelScreenUIList_C.argtypes = [ctypes.POINTER(ctypes.c_int)]
moza.getSteeringWheelScreenUIList_C.restype = ctypes.c_void_p


# ---------- Привязка C-функций (сеттеры) ----------

moza.setSteeringWheelShiftIndicatorBrightness_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelShiftIndicatorBrightness_C.restype = ctypes.c_int

moza.setSteeringWheelClutchPaddleAxisMode_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelClutchPaddleAxisMode_C.restype = ctypes.c_int

moza.setSteeringWheelClutchPaddleCombinePos_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelClutchPaddleCombinePos_C.restype = ctypes.c_int

moza.setSteeringWheelKnobMode_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelKnobMode_C.restype = ctypes.c_int

moza.setSteeringWheelJoystickHatswitchMode_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelJoystickHatswitchMode_C.restype = ctypes.c_int

moza.setSteeringWheelShiftIndicatorSwitch_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelShiftIndicatorSwitch_C.restype = ctypes.c_int

moza.setSteeringWheelShiftIndicatorMode_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelShiftIndicatorMode_C.restype = ctypes.c_int

moza.setSteeringWheelSpeedUnit_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelSpeedUnit_C.restype = ctypes.c_int

moza.setSteeringWheelTemperatureUnit_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelTemperatureUnit_C.restype = ctypes.c_int

moza.setSteeringWheelScreenBrightness_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelScreenBrightness_C.restype = ctypes.c_int

moza.setSteeringWheelScreenCurrentUI_C.argtypes = [ctypes.c_int]
moza.setSteeringWheelScreenCurrentUI_C.restype = ctypes.c_int


# ---------- Питоновские обёртки ----------

def get_shift_indicator_brightness() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelShiftIndicatorBrightness_C)

def set_shift_indicator_brightness(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelShiftIndicatorBrightness_C, v)

def get_clutch_paddle_axis_mode() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelClutchPaddleAxisMode_C)

def get_clutch_paddle_combine_pos() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelClutchPaddleCombinePos_C)

def get_knob_mode() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelKnobMode_C)

def get_joystick_hatswitch_mode() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelJoystickHatswitchMode_C)

def get_shift_indicator_switch() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelShiftIndicatorSwitch_C)

def get_shift_indicator_mode() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelShiftIndicatorMode_C)

def get_speed_unit() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelSpeedUnit_C)

def get_temperature_unit() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelTemperatureUnit_C)

def get_screen_brightness() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelScreenBrightness_C)

def get_screen_current_ui() -> Tuple[int, int]:
    return _call_with_err_int(moza.getSteeringWheelScreenCurrentUI_C)


# ---------- Питоновские обёртки (сеттеры) ----------

def set_clutch_paddle_axis_mode(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelClutchPaddleAxisMode_C, v)

def set_clutch_paddle_combine_pos(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelClutchPaddleCombinePos_C, v)

def set_knob_mode(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelKnobMode_C, v)

def set_joystick_hatswitch_mode(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelJoystickHatswitchMode_C, v)

def set_shift_indicator_switch(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelShiftIndicatorSwitch_C, v)

def set_shift_indicator_mode(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelShiftIndicatorMode_C, v)

def set_speed_unit(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelSpeedUnit_C, v)

def set_temperature_unit(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelTemperatureUnit_C, v)

def set_screen_brightness(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelScreenBrightness_C, v)

def set_screen_current_ui(v: int) -> int:
    return _call_setter_int(moza.setSteeringWheelScreenCurrentUI_C, v)