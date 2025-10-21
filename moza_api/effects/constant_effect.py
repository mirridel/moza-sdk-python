import ctypes
from ctypes import c_void_p, c_long, c_int, POINTER, byref
from .abstract_effect import Effect, _lib, ERRORCODE, HWND, EffectHandle

# Methods
_lib.createWheelbaseETConstantForce_C.restype = EffectHandle
_lib.createWheelbaseETConstantForce_C.argtypes = [HWND, POINTER(ERRORCODE)]

_lib.ETConstantForce_magnitude.restype = c_long
_lib.ETConstantForce_magnitude.argtypes = [EffectHandle]

_lib.ETConstantForce_setMagnitude.restype = None
_lib.ETConstantForce_setMagnitude.argtypes = [EffectHandle, c_long]

# Class
class ConstantForce(Effect):
    def __init__(self, hwnd: int = 0):
        err = ERRORCODE()
        handle = _lib.createWheelbaseETConstantForce_C(HWND(hwnd), byref(err))
        if not handle or err.value != 0:
            raise RuntimeError(f"createWheelbaseETConstantForce_C failed, err={err.value}")
        super().__init__(handle)

    def magnitude(self) -> int:
        return int(_lib.ETConstantForce_magnitude(self._h))

    def set_magnitude(self, mag: int):
        _lib.ETConstantForce_setMagnitude(self._h, c_long(mag))
