"""
display.py
-----------------
Display settings management.\n
NOTE: Moza Display is required.
"""

import ctypes
from ctypes import c_int, c_void_p, c_char_p, POINTER, byref, cast
from typing import Dict, Tuple

from .enum_code import ErrorCode
from .core import _lib


# getDisplayScreenSpeedUnit_C
_lib.getDisplayScreenSpeedUnit_C.argtypes = [POINTER(c_int)]
_lib.getDisplayScreenSpeedUnit_C.restype = c_int


def get_screen_speed_unit() -> Tuple[int, ErrorCode]:
    """
    Get the speed unit of the display.

    Returns
    -------
    (int, ErrorCode)
        A tuple where the first item is the speed unit identifier (e.g., 0 = km/h, 1 = mph),
        and the second item is the error code indicating success or failure.
    """
    err = c_int(0)
    value = _lib.getDisplayScreenSpeedUnit_C(byref(err))
    return value, ErrorCode(err.value)


# getDisplayScreenTemperatureUnit_C
_lib.getDisplayScreenTemperatureUnit_C.argtypes = [POINTER(c_int)]
_lib.getDisplayScreenTemperatureUnit_C.restype = c_int


def get_screen_temperature_unit() -> Tuple[int, ErrorCode]:
    """
    Get the temperature unit of the display.

    Returns
    -------
    (int, ErrorCode)
        A tuple where the first item is the temperature unit identifier (e.g., 0 = °C, 1 = °F),
        and the second item is the error code indicating success or failure.
    """
    err = c_int(0)
    res = _lib.getDisplayScreenTemperatureUnit_C(byref(err))
    return res, ErrorCode(err.value)


# getDisplayScreenScreenBrightness_C
_lib.getDisplayScreenScreenBrightness_C.argtypes = [POINTER(c_int)]
_lib.getDisplayScreenScreenBrightness_C.restype = c_int


def get_screen_brightness() -> Tuple[int, ErrorCode]:
    """
    Get the screen brightness of the display.

    Returns
    -------
    (int, ErrorCode)
        A tuple where the first item is the brightness value (0-100),
        and the second item is the error code indicating success or failure.
    """
    err = c_int(0)
    res = _lib.getDisplayScreenScreenBrightness_C(byref(err))
    return res, ErrorCode(err.value)


# getDisplayScreenScreenUIList_C
_lib.getDisplayScreenScreenUIList_C.argtypes = [POINTER(c_int), POINTER(c_int)]
_lib.getDisplayScreenScreenUIList_C.restype = POINTER(c_int)
_lib.freeCStringArray_C.argtypes = [POINTER(c_int)]
_lib.freeCStringArray_C.restype = None


class _CStringArray(ctypes.Structure):
    _fields_ = [
        ("count", c_int),
        ("reserved", c_int),
        ("data", c_void_p),
        ("reserved2", c_int),
    ]


def get_screen_ui_list() -> Tuple[Dict[int, str], ErrorCode]:
    """
    Get the list of available display UIs.

    Returns
    -------
    (dict[int, str], ErrorCode)
        A tuple where the first element is a dictionary mapping UI identifiers (int)
        to their string names, and the second element is the error code indicating
        success or failure.
    """
    # Prepare containers
    param = _CStringArray()
    err = c_int(0)

    # Call DLL
    _lib.getDisplayScreenScreenUIList_C(cast(byref(param), POINTER(c_int)), byref(err))

    result: Dict[int, str] = {}

    if param.count > 0 and param.data:
        # Each entry is 16 bytes: int id + char* string
        EntryArray = (c_int * 2) * param.count
        base_ptr = cast(param.data, POINTER(c_void_p))

        for i in range(param.count):
            # offset = i * 16
            entry_addr = param.data + i * 16
            ui_id = ctypes.cast(entry_addr, POINTER(c_int))[0]
            ui_str_ptr = ctypes.cast(entry_addr + 8, POINTER(c_char_p))[0]
            if ui_str_ptr:
                result[ui_id] = ui_str_ptr.decode("utf-8")

    # Free memory allocated by DLL
    _lib.freeCStringArray_C(cast(byref(param), POINTER(c_int)))

    return result, ErrorCode(err.value)


# getDisplayScreenScreenCurrentUI_C
_lib.getDisplayScreenScreenCurrentUI_C.argtypes = [POINTER(c_int)]
_lib.getDisplayScreenScreenCurrentUI_C.restype = c_int


def get_screen_current_ui() -> Tuple[int, ErrorCode]:
    """
    Get the current UI of the display.

    Returns
    -------
    (int, ErrorCode)
        A tuple where the first element is the current UI identifier,
        and the second element is the error code indicating success or failure.
    """
    err = c_int(0)
    res = _lib.getDisplayScreenScreenCurrentUI_C(byref(err))
    return res, ErrorCode(err.value)


# setDisplayScreenSpeedUnit_C
_lib.setDisplayScreenSpeedUnit_C.argtypes = [c_int]
_lib.setDisplayScreenSpeedUnit_C.restype = c_int


def set_screen_speed_unit(v: int) -> ErrorCode:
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
    return ErrorCode(_lib.setDisplayScreenSpeedUnit_C(v))


# setDisplayScreenTemperatureUnit_C
_lib.setDisplayScreenTemperatureUnit_C.argtypes = [c_int]
_lib.setDisplayScreenTemperatureUnit_C.restype = c_int


def set_screen_temperature_unit(v: int) -> ErrorCode:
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
    return ErrorCode(_lib.setDisplayScreenTemperatureUnit_C(v))


# setDisplayScreenScreenBrightness_C
_lib.setDisplayScreenScreenBrightness_C.argtypes = [c_int]
_lib.setDisplayScreenScreenBrightness_C.restype = c_int


def set_screen_brightness(v: int) -> ErrorCode:
    """
    Set the brightness of the display.

    Parameters
    ----------
    v : int
        Brightness value, effective range 0-100.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setDisplayScreenScreenBrightness_C(v))


# setDisplayScreenScreenCurrentUI_C
_lib.setDisplayScreenScreenCurrentUI_C.argtypes = [c_int]
_lib.setDisplayScreenScreenCurrentUI_C.restype = c_int


def set_screen_current_ui(v: int) -> ErrorCode:
    """
    Set the current UI of the display.

    Parameters
    ----------
    v : int
        UI identifier to activate.

    Returns
    -------
    ErrorCode
        Error code indicating success or failure.
    """
    return ErrorCode(_lib.setDisplayScreenScreenCurrentUI_C(v))
