from ctypes import c_void_p, c_long, c_ulong, POINTER, byref
from .abstract_effect import Effect, _lib, ERRORCODE, HWND, EffectHandle

# Methods
_lib.createWheelbaseETFriction_C.restype = EffectHandle
_lib.createWheelbaseETFriction_C.argtypes = [HWND, POINTER(ERRORCODE)]

_lib.ETFriction_offset.restype = c_long
_lib.ETFriction_offset.argtypes = [EffectHandle]

_lib.ETFriction_setOffset.restype = None
_lib.ETFriction_setOffset.argtypes = [EffectHandle, c_long]

_lib.ETFriction_positiveCoefficient.restype = c_long
_lib.ETFriction_positiveCoefficient.argtypes = [EffectHandle]

_lib.ETFriction_setPositiveCoefficient.restype = None
_lib.ETFriction_setPositiveCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETFriction_negativeCoefficient.restype = c_long
_lib.ETFriction_negativeCoefficient.argtypes = [EffectHandle]

_lib.ETFriction_setNegativeCoefficient.restype = None
_lib.ETFriction_setNegativeCoefficient.argtypes = [EffectHandle, c_long]

_lib.ETFriction_positiveSaturation.restype = c_ulong
_lib.ETFriction_positiveSaturation.argtypes = [EffectHandle]

_lib.ETFriction_setPositiveSaturation.restype = None
_lib.ETFriction_setPositiveSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETFriction_negativeSaturation.restype = c_ulong
_lib.ETFriction_negativeSaturation.argtypes = [EffectHandle]

_lib.ETFriction_setNegativeSaturation.restype = None
_lib.ETFriction_setNegativeSaturation.argtypes = [EffectHandle, c_ulong]

_lib.ETFriction_deadBand.restype = c_long
_lib.ETFriction_deadBand.argtypes = [EffectHandle]

_lib.ETFriction_setDeadBand.restype = None
_lib.ETFriction_setDeadBand.argtypes = [EffectHandle, c_long]


class Friction(Effect):
    def __init__(self, hwnd: int = 0):
        err = ERRORCODE()
        handle = _lib.createWheelbaseETFriction_C(HWND(hwnd), byref(err))
        if not handle or err.value != 0:
            raise RuntimeError(f"createWheelbaseETFriction_C failed, err={err.value}")
        super().__init__(handle)

    def offset(self) -> int:
        return int(_lib.ETFriction_offset(self._h))

    def set_offset(self, offset: int):
        _lib.ETFriction_setOffset(self._h, c_long(offset))

    def positive_coefficient(self) -> int:
        return int(_lib.ETFriction_positiveCoefficient(self._h))

    def set_positive_coefficient(self, coeff: int):
        _lib.ETFriction_setPositiveCoefficient(self._h, c_long(coeff))

    def negative_coefficient(self) -> int:
        return int(_lib.ETFriction_negativeCoefficient(self._h))

    def set_negative_coefficient(self, coeff: int):
        _lib.ETFriction_setNegativeCoefficient(self._h, c_long(coeff))

    def positive_saturation(self) -> int:
        return int(_lib.ETFriction_positiveSaturation(self._h))

    def set_positive_saturation(self, sat: int):
        _lib.ETFriction_setPositiveSaturation(self._h, c_ulong(sat))

    def negative_saturation(self) -> int:
        return int(_lib.ETFriction_negativeSaturation(self._h))

    def set_negative_saturation(self, sat: int):
        _lib.ETFriction_setNegativeSaturation(self._h, c_ulong(sat))

    def dead_band(self) -> int:
        return int(_lib.ETFriction_deadBand(self._h))

    def set_dead_band(self, db: int):
        _lib.ETFriction_setDeadBand(self._h, c_long(db))