import ctypes
from ctypes import c_long, c_ulong, POINTER, byref
from .abstract_effect import Effect, _lib, ERRORCODE, HWND, EffectHandle

# Methods
_lib.createWheelbaseETDamper_C.restype = EffectHandle
_lib.createWheelbaseETDamper_C.argtypes = [HWND, POINTER(ERRORCODE)]

_lib.ETDamper_offset.restype = c_long
_lib.ETDamper_offset.argtypes = [EffectHandle]

_lib.ETDamper_setOffset.restype = None
_lib.ETDamper_setOffset.argtypes = [EffectHandle, c_long]

_lib.ETDamper_positiveCoefficient.restype = c_long
_lib.ETDamper_positiveCoefficient.argtypes = [EffectHandle]

_lib.ETDamper_setPositiveCoefficient.restype = None
_lib.ETDamper_setPositiveCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETDamper_negativeCoefficient.restype = c_long
_lib.ETDamper_negativeCoefficient.argtypes = [EffectHandle]

_lib.ETDamper_setNegativeCoefficient.restype = None
_lib.ETDamper_setNegativeCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETDamper_positiveSaturation.restype = c_ulong
_lib.ETDamper_positiveSaturation.argtypes = [EffectHandle]

_lib.ETDamper_setPositiveSaturation.restype = None
_lib.ETDamper_setPositiveSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETDamper_negativeSaturation.restype = c_ulong
_lib.ETDamper_negativeSaturation.argtypes = [EffectHandle]

_lib.ETDamper_setNegativeSaturation.restype = None
_lib.ETDamper_setNegativeSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETDamper_deadBand.restype = c_long
_lib.ETDamper_deadBand.argtypes = [EffectHandle]

_lib.ETDamper_setDeadBand.restype = None
_lib.ETDamper_setDeadBand.argtypes = [EffectHandle, c_long]


class Damper(Effect):
    def __init__(self, hwnd: int = 0):
        err = ERRORCODE()
        handle = _lib.createWheelbaseETDamper_C(HWND(hwnd), byref(err))
        if not handle or err.value != 0:
            raise RuntimeError(f"createWheelbaseETDamper_C failed, err={err.value}")
        super().__init__(handle)

    def offset(self) -> int:
        return int(_lib.ETDamper_offset(self._h))

    def set_offset(self, offset: int):
        _lib.ETDamper_setOffset(self._h, c_long(offset))

    def positive_coefficient(self) -> int:
        return int(_lib.ETDamper_positiveCoefficient(self._h))

    def set_positive_coefficient(self, coeff: int):
        _lib.ETDamper_setPositiveCoefficient(self._h, c_long(coeff))

    def negative_coefficient(self) -> int:
        return int(_lib.ETDamper_negativeCoefficient(self._h))

    def set_negative_coefficient(self, coeff: int):
        _lib.ETDamper_setNegativeCoefficient(self._h, c_long(coeff))

    def positive_saturation(self) -> int:
        return int(_lib.ETDamper_positiveSaturation(self._h))

    def set_positive_saturation(self, sat: int):
        _lib.ETDamper_setPositiveSaturation(self._h, c_ulong(sat))

    def negative_saturation(self) -> int:
        return int(_lib.ETDamper_negativeSaturation(self._h))

    def set_negative_saturation(self, sat: int):
        _lib.ETDamper_setNegativeSaturation(self._h, c_ulong(sat))

    def dead_band(self) -> int:
        return int(_lib.ETDamper_deadBand(self._h))

    def set_dead_band(self, db: int):
        _lib.ETDamper_setDeadBand(self._h, c_long(db))