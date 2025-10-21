from ctypes import c_void_p, c_long, c_ulong, POINTER, byref
from .abstract_effect import Effect, _lib, ERRORCODE, HWND, EffectHandle

# Methods
_lib.createWheelbaseETInertia_C.restype = EffectHandle
_lib.createWheelbaseETInertia_C.argtypes = [HWND, POINTER(ERRORCODE)]

_lib.ETInertia_offset.restype = c_long
_lib.ETInertia_offset.argtypes = [EffectHandle]

_lib.ETInertia_setOffset.restype = None
_lib.ETInertia_setOffset.argtypes = [EffectHandle, c_long]

_lib.ETInertia_positiveCoefficient.restype = c_long
_lib.ETInertia_positiveCoefficient.argtypes = [EffectHandle]

_lib.ETInertia_setPositiveCoefficient.restype = None
_lib.ETInertia_setPositiveCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETInertia_negativeCoefficient.restype = c_long
_lib.ETInertia_negativeCoefficient.argtypes = [EffectHandle]

_lib.ETInertia_setNegativeCoefficient.restype = None
_lib.ETInertia_setNegativeCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETInertia_positiveSaturation.restype = c_ulong
_lib.ETInertia_positiveSaturation.argtypes = [EffectHandle]

_lib.ETInertia_setPositiveSaturation.restype = None
_lib.ETInertia_setPositiveSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETInertia_negativeSaturation.restype = c_ulong
_lib.ETInertia_negativeSaturation.argtypes = [EffectHandle]

_lib.ETInertia_setNegativeSaturation.restype = None
_lib.ETInertia_setNegativeSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETInertia_deadBand.restype = c_long
_lib.ETInertia_deadBand.argtypes = [EffectHandle]

_lib.ETInertia_setDeadBand.restype = None
_lib.ETInertia_setDeadBand.argtypes = [EffectHandle, c_long]

# Class
class Inertia(Effect):
    def __init__(self, hwnd: int = 0):
        err = ERRORCODE()
        handle = _lib.createWheelbaseETInertia_C(HWND(hwnd), byref(err))
        if not handle or err.value != 0:
            raise RuntimeError(f"createWheelbaseETInertia_C failed, err={err.value}")
        super().__init__(handle)

    def offset(self) -> int:
        return int(_lib.ETInertia_offset(self._h))

    def set_offset(self, offset: int):
        _lib.ETInertia_setOffset(self._h, c_long(offset))

    def positive_coefficient(self) -> int:
        return int(_lib.ETInertia_positiveCoefficient(self._h))

    def set_positive_coefficient(self, coeff: int):
        _lib.ETInertia_setPositiveCoefficient(self._h, c_long(coeff))

    def negative_coefficient(self) -> int:
        return int(_lib.ETInertia_negativeCoefficient(self._h))

    def set_negative_coefficient(self, coeff: int):
        _lib.ETInertia_setNegativeCoefficient(self._h, c_long(coeff))

    def positive_saturation(self) -> int:
        return int(_lib.ETInertia_positiveSaturation(self._h))

    def set_positive_saturation(self, sat: int):
        _lib.ETInertia_setPositiveSaturation(self._h, c_ulong(sat))

    def negative_saturation(self) -> int:
        return int(_lib.ETInertia_negativeSaturation(self._h))

    def set_negative_saturation(self, sat: int):
        _lib.ETInertia_setNegativeSaturation(self._h, c_ulong(sat))

    def dead_band(self) -> int:
        return int(_lib.ETInertia_deadBand(self._h))

    def set_dead_band(self, db: int):
        _lib.ETInertia_setDeadBand(self._h, c_long(db))