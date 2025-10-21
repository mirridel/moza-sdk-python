"""
Abstract class "Effect" for Force Feedback effects.
"""

import ctypes
from ctypes import c_void_p, c_ulong, c_long, c_int, c_char_p
from ..core import _lib

ERRORCODE = c_int
EffectHandle = c_void_p
HWND = c_void_p

# Methods
_lib.Effect_start.restype = None
_lib.Effect_start.argtypes = [EffectHandle]

_lib.Effect_stop.restype = None
_lib.Effect_stop.argtypes = [EffectHandle]

_lib.Effect_setDuration.restype = None
_lib.Effect_setDuration.argtypes = [EffectHandle, c_ulong]

_lib.Effect_setAttackLevel.restype = None
_lib.Effect_setAttackLevel.argtypes = [EffectHandle, c_ulong]

_lib.Effect_setAttackTime.restype = None
_lib.Effect_setAttackTime.argtypes = [EffectHandle, c_ulong]

_lib.Effect_attackLevel.restype = c_ulong
_lib.Effect_attackLevel.argtypes = [EffectHandle]

_lib.Effect_attackTime.restype = c_ulong
_lib.Effect_attackTime.argtypes = [EffectHandle]

_lib.Effect_setFadeLevel.restype = None
_lib.Effect_setFadeLevel.argtypes = [EffectHandle, c_ulong]

_lib.Effect_setFadeTime.restype = None
_lib.Effect_setFadeTime.argtypes = [EffectHandle, c_ulong]

_lib.Effect_fadeLevel.restype = c_ulong
_lib.Effect_fadeLevel.argtypes = [EffectHandle]

_lib.Effect_fadeTime.restype = c_ulong
_lib.Effect_fadeTime.argtypes = [EffectHandle]

_lib.Effect_setGain.restype = None
_lib.Effect_setGain.argtypes = [EffectHandle, c_ulong]

_lib.Effect_gain.restype = c_ulong
_lib.Effect_gain.argtypes = [EffectHandle]

_lib.Effect_setTriggerButton.restype = None
_lib.Effect_setTriggerButton.argtypes = [EffectHandle, c_ulong]

_lib.Effect_triggerButton.restype = c_ulong
_lib.Effect_triggerButton.argtypes = [EffectHandle]

_lib.Effect_setTriggerRepeatInterval.restype = None
_lib.Effect_setTriggerRepeatInterval.argtypes = [EffectHandle, c_ulong]

_lib.Effect_triggerRepeatInterval.restype = c_ulong
_lib.Effect_triggerRepeatInterval.argtypes = [EffectHandle]

_lib.Effect_setSamplePeriod.restype = None
_lib.Effect_setSamplePeriod.argtypes = [EffectHandle, c_ulong]

_lib.Effect_samplePeriod.restype = c_ulong
_lib.Effect_samplePeriod.argtypes = [EffectHandle]

_lib.Effect_setXDirection.restype = None
_lib.Effect_setXDirection.argtypes = [EffectHandle, c_long]

_lib.Effect_xDirection.restype = c_long
_lib.Effect_xDirection.argtypes = [EffectHandle]

_lib.Effect_setEffectName.restype = None
_lib.Effect_setEffectName.argtypes = [EffectHandle, c_char_p]

_lib.Effect_effectName.restype = c_char_p
_lib.Effect_effectName.argtypes = [EffectHandle]

_lib.Effect_setIndex.restype = None
_lib.Effect_setIndex.argtypes = [EffectHandle, c_ulong]

_lib.Effect_index.restype = c_int
_lib.Effect_index.argtypes = [EffectHandle]

# Class
class Effect:
    def __init__(self, handle: EffectHandle):
        self._h = handle

    # Start
    def start(self):
        _lib.Effect_start(self._h)

    # Stop
    def stop(self):
        _lib.Effect_stop(self._h)

    # Duration
    def set_duration(self, duration: int):
        _lib.Effect_setDuration(self._h, c_ulong(duration))

    # Attack
    def set_attack_level(self, level: int):
        _lib.Effect_setAttackLevel(self._h, c_ulong(level))

    def set_attack_time(self, time: int):
        _lib.Effect_setAttackTime(self._h, c_ulong(time))

    def attack_level(self) -> int:
        return int(_lib.Effect_attackLevel(self._h))
    
    def attack_time(self) -> int:
        return int(_lib.Effect_attackTime(self._h))

    # Fade
    def set_fade_level(self, level: int):
        _lib.Effect_setFadeLevel(self._h, c_ulong(level))

    def set_fade_time(self, time: int):
        _lib.Effect_setFadeTime(self._h, c_ulong(time))

    def fade_level(self) -> int:
        return int(_lib.Effect_fadeLevel(self._h))

    def fade_time(self) -> int:
        return int(_lib.Effect_fadeTime(self._h))

    # Gain
    def set_gain(self, gain: int):
        _lib.Effect_setGain(self._h, c_ulong(gain))

    def gain(self) -> int:
        return int(_lib.Effect_gain(self._h))

    # Trigger
    def set_trigger_button(self, button: int):
        _lib.Effect_setTriggerButton(self._h, c_ulong(button))

    def trigger_button(self) -> int:
        return int(_lib.Effect_triggerButton(self._h))

    def set_trigger_repeat_interval(self, interval: int):
        _lib.Effect_setTriggerRepeatInterval(self._h, c_ulong(interval))

    def trigger_repeat_interval(self) -> int:
        return int(_lib.Effect_triggerRepeatInterval(self._h))

    # Sample period
    def set_sample_period(self, period: int):
        _lib.Effect_setSamplePeriod(self._h, c_ulong(period))

    def sample_period(self) -> int:
        return int(_lib.Effect_samplePeriod(self._h))

    # X direction
    def set_x_direction(self, degree: int):
        _lib.Effect_setXDirection(self._h, c_long(degree))

    def x_direction(self) -> int:
        return int(_lib.Effect_xDirection(self._h))

    # Effect name
    def set_effect_name(self, name: str, codec: str = 'utf-8'):
        _lib.Effect_setEffectName(self._h, name.encode(codec))

    def effect_name(self, codec: str = 'utf-8') -> str:
        return _lib.Effect_effectName(self._h).decode(codec)

    # Effect index
    def set_index(self, idx: int):
        _lib.Effect_setIndex(self._h, c_ulong(idx))

    def index(self) -> int:
        return int(_lib.Effect_index(self._h))
