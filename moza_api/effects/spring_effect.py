import ctypes
from ctypes import c_void_p, c_long, c_ulong, POINTER, byref
from .abstract_effect import Effect, _lib, ERRORCODE, HWND, EffectHandle

# Methods
_lib.createWheelbaseETSpring_C.restype = EffectHandle
_lib.createWheelbaseETSpring_C.argtypes = [HWND, POINTER(ERRORCODE)]

_lib.ETSpring_offset.restype = c_long
_lib.ETSpring_offset.argtypes = [EffectHandle]

_lib.ETSpring_setOffset.restype = None
_lib.ETSpring_setOffset.argtypes = [EffectHandle, c_long]

_lib.ETSpring_positiveCoefficient.restype = c_long
_lib.ETSpring_positiveCoefficient.argtypes = [EffectHandle]

_lib.ETSpring_setPositiveCoefficient.restype = None
_lib.ETSpring_setPositiveCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETSpring_negativeCoefficient.restype = c_long
_lib.ETSpring_negativeCoefficient.argtypes = [EffectHandle]

_lib.ETSpring_setNegativeCoefficient.restype = None
_lib.ETSpring_setNegativeCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETSpring_positiveSaturation.restype = c_ulong
_lib.ETSpring_positiveSaturation.argtypes = [EffectHandle]

_lib.ETSpring_setPositiveSaturation.restype = None
_lib.ETSpring_setPositiveSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETSpring_negativeSaturation.restype = c_ulong
_lib.ETSpring_negativeSaturation.argtypes = [EffectHandle]

_lib.ETSpring_setNegativeSaturation.restype = None
_lib.ETSpring_setNegativeSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETSpring_deadBand.restype = c_long
_lib.ETSpring_deadBand.argtypes = [EffectHandle]

_lib.ETSpring_setDeadBand.restype = None
_lib.ETSpring_setDeadBand.argtypes = [EffectHandle, c_long]

# Class
class Spring(Effect):
    def __init__(self, hwnd: int = 0):
        err = ERRORCODE()
        handle = _lib.createWheelbaseETSpring_C(HWND(hwnd), byref(err))
        if not handle or err.value != 0:
            raise RuntimeError(f"createWheelbaseETSpring_C failed, err={err.value}")
        super().__init__(handle)

    def offset(self) -> int:
        return int(_lib.ETSpring_offset(self._h))

    def set_offset(self, offset: int):
        _lib.ETSpring_setOffset(self._h, c_long(offset))

    def positive_coefficient(self) -> int:
        return int(_lib.ETSpring_positiveCoefficient(self._h))

    def set_positive_coefficient(self, coeff: int):
        _lib.ETSpring_setPositiveCoefficient(self._h, c_long(coeff))

    def negative_coefficient(self) -> int:
        return int(_lib.ETSpring_negativeCoefficient(self._h))

    def set_negative_coefficient(self, coeff: int):
        _lib.ETSpring_setNegativeCoefficient(self._h, c_long(coeff))

    def positive_saturation(self) -> int:
        return int(_lib.ETSpring_positiveSaturation(self._h))

    def set_positive_saturation(self, sat: int):
        _lib.ETSpring_setPositiveSaturation(self._h, c_ulong(sat))

    def negative_saturation(self) -> int:
        return int(_lib.ETSpring_negativeSaturation(self._h))

    def set_negative_saturation(self, sat: int):
        _lib.ETSpring_setNegativeSaturation(self._h, c_ulong(sat))

    def dead_band(self) -> int:
        return int(_lib.ETSpring_deadBand(self._h))

    def set_dead_band(self, db: int):
        _lib.ETSpring_setDeadBand(self._h, c_long(db))