import ctypes
from ctypes import c_void_p, c_ulong, c_long, c_int, POINTER, byref
from .abstract_effect import Effect, _lib, ERRORCODE, HWND, EffectHandle

# Methods
_lib.createWheelbaseETSine_C.restype = EffectHandle
_lib.createWheelbaseETSine_C.argtypes = [HWND, POINTER(ERRORCODE)]

_lib.ETSine_magnitude.restype = c_ulong
_lib.ETSine_magnitude.argtypes = [EffectHandle]

_lib.ETSine_phase.restype = c_ulong
_lib.ETSine_phase.argtypes = [EffectHandle]

_lib.ETSine_setMagnitude.restype = None
_lib.ETSine_setMagnitude.argtypes = [EffectHandle, c_ulong]

_lib.ETSine_setOffset.restype = None
_lib.ETSine_setOffset.argtypes = [EffectHandle, c_long]

_lib.ETSine_setPeriod.restype = None
_lib.ETSine_setPeriod.argtypes = [EffectHandle, c_ulong]

_lib.ETSine_setPhase.restype = None
_lib.ETSine_setPhase.argtypes = [EffectHandle, c_ulong]

# Class
class ETSine(Effect):
    def __init__(self, hwnd: int = 0):
        err = ERRORCODE()
        self._h = _lib.createWheelbaseETSine_C(HWND(hwnd), byref(err))
        if not self._h or err.value != 0:
            raise RuntimeError(f"createWheelbaseETSine_C failed, err={err.value}")

    def magnitude(self) -> int:
        return int(_lib.ETSine_magnitude(self._h))

    def phase(self) -> int:
        return int(_lib.ETSine_phase(self._h))

    def set_magnitude(self, mag: int):
        _lib.ETSine_setMagnitude(self._h, c_ulong(mag))

    def set_offset(self, offset: int):
        _lib.ETSine_setOffset(self._h, c_long(offset))

    def set_period(self, period: int):
        _lib.ETSine_setPeriod(self._h, c_ulong(period))

    def set_phase(self, phase: int):
        _lib.ETSine_setPhase(self._h, c_ulong(phase))
