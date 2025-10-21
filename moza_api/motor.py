import ctypes
import os
from typing import Dict, Tuple
import re
from .core import _lib as moza

def _call_with_err(func) -> Tuple[int, int]:
    err = ctypes.c_int(0)
    value = func(ctypes.byref(err))
    return value, err.value

def _call_setter(func, *args) -> int:
    return func(*args)

_DLL_FUNCTIONS = [
    "getMotorLimitAngle",
    "getMotorRoadSensitivity",
    "getMotorFfbStrength",
    "getMotorLimitWheelSpeed",
    "getMotorSpringStrength",
    "getMotorNaturalDamper",
    "getMotorNaturalFriction",
    "getMotorSpeedDamping",
    "getMotorPeakTorque",
    "getMotorNaturalInertiaRatio",
    "getMotorNaturalInertia",
]

_SET_DLL_FUNCTIONS = [
    "setMotorRoadSensitivity",
    "setMotorFfbStrength",
    "setMotorLimitWheelSpeed",
    "setMotorSpringStrength",
    "setMotorNaturalDamper",
    "setMotorNaturalFriction",
    "setMotorSpeedDamping",
    "setMotorPeakTorque",
    "setMotorNaturalInertiaRatio",
    "setMotorNaturalInertia",
    "setMotorSpeedDampingStartPoint",
    "setMotorHandsOffProtection",
    "setMotorFfbReverse"
]

for name in _DLL_FUNCTIONS:
    dll_name = f"{name}_C"
    func = getattr(moza, dll_name)
    func.argtypes = [ctypes.POINTER(ctypes.c_int)]
    func.restype = ctypes.c_int


for name in _SET_DLL_FUNCTIONS:
    dll_name = f"{name}_C"
    func = getattr(moza, dll_name)
    func.argtypes = [ctypes.c_int]
    func.restype = ctypes.c_int


moza.getMotorLimitAngle_C.argtypes = [
    ctypes.POINTER(ctypes.c_int),
    ctypes.POINTER(ctypes.c_int),
    ctypes.POINTER(ctypes.c_int),
]
moza.getMotorLimitAngle_C.restype = None

def get_limit_angle() -> Tuple[int, int, int]:
    """
    Return (max_angle, ingame_max_angle, error_code).
    """
    min_angle = ctypes.c_int(0)
    max_angle = ctypes.c_int(0)
    err = ctypes.c_int(0)

    moza.getMotorLimitAngle_C(
        ctypes.byref(min_angle),
        ctypes.byref(max_angle),
        ctypes.byref(err),
    )

    return min_angle.value, max_angle.value, err.value


def get_road_sensitivity() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorRoadSensitivity_C)

def get_ffb_strength() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorFfbStrength_C)

def get_limit_wheel_speed() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorLimitWheelSpeed_C)

def get_spring_strength() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorSpringStrength_C)

def get_natural_damper() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorNaturalDamper_C)

def get_natural_friction() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorNaturalFriction_C)

def get_speed_damping() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorSpeedDamping_C)

def get_peak_torque() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorPeakTorque_C)

def get_natural_inertia_ratio() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorNaturalInertiaRatio_C)

def get_natural_inertia() -> Tuple[int, int]:
    return _call_with_err(moza.getMotorNaturalInertia_C)

moza.setMotorLimitAngle_C.argtypes = [ctypes.c_int, ctypes.c_int]
moza.setMotorLimitAngle_C.restype = ctypes.c_int

def set_limit_angle(limit_angle: int, ingame_limit_angle: int) -> int:
    """
    Set the motor angle limit.
    """
    return moza.setMotorLimitAngle_C(ctypes.c_int(limit_angle), ctypes.c_int(ingame_limit_angle))

def set_road_sensitivity(d: int) -> int:
    return _call_setter(moza.setMotorRoadSensitivity_C, d)

def set_ffb_strength(d: int) -> int:
    return _call_setter(moza.setMotorFfbStrength_C, d)

def set_limit_wheel_speed(d: int) -> int:
    return _call_setter(moza.setMotorLimitWheelSpeed_C, d)

def set_spring_strength(d: int) -> int:
    return _call_setter(moza.setMotorSpringStrength_C, d)

def set_natural_damper(d: int) -> int:
    return _call_setter(moza.setMotorNaturalDamper_C, d)

def set_natural_friction(d: int) -> int:
    return _call_setter(moza.setMotorNaturalFriction_C, d)

def set_speed_damping(d: int) -> int:
    return _call_setter(moza.setMotorSpeedDamping_C, d)

def set_peak_torque(d: int) -> int:
    return _call_setter(moza.setMotorPeakTorque_C, d)

def set_natural_inertia_ratio(d: int) -> int:
    return _call_setter(moza.setMotorNaturalInertiaRatio_C, d)

def set_natural_inertia(d: int) -> int:
    return _call_setter(moza.setMotorNaturalInertia_C, d)

# Soft restart of motor
moza.setMotorLimitAngle_C.argtypes = None
moza.setMotorLimitAngle_C.restype = ctypes.c_int
def soft_reboot() -> int:
    return moza.SoftReboot_C()

# Steering wheel alignment
moza.CenterWheel_C.argtypes = None
moza.CenterWheel_C.restype = ctypes.c_int
def soft_reboot() -> int:
    return moza.CenterWheel_C()

class _KVArrayHeader(ctypes.Structure):
    _fields_ = [
        ("count", ctypes.c_int),
        ("_reserved1", ctypes.c_int),
        ("data", ctypes.c_void_p),
        ("_reserved2", ctypes.c_int),
    ]

class _KVRecord(ctypes.Structure):
    _fields_ = [
        ("value", ctypes.c_int),
        ("_pad", ctypes.c_int),
        ("key", ctypes.c_char_p),
    ]

moza.getMotorEqualizerAmp_C.argtypes = [
    ctypes.POINTER(_KVArrayHeader),
    ctypes.POINTER(ctypes.c_int),
]
moza.getMotorEqualizerAmp_C.restype = ctypes.POINTER(ctypes.c_int)

# Normalize equalizers results
EQUALIZER_RENAME = {
    "EqualizerAmp7_5":  "ffb_effect_equalizer_10hz",
    "EqualizerAmp13":   "ffb_effect_equalizer_15hz",
    "EqualizerAmp22_5": "ffb_effect_equalizer_25hz",
    "EqualizerAmp39":   "ffb_effect_equalizer_40hz",
    "EqualizerAmp55":   "ffb_effect_equalizer_60hz",
    "EqualizerAmp100":  "ffb_effect_equalizer_100hz",
}

def normalize_equalizer(eq: Dict[str, int]) -> Dict[str, int]:
    renamed = {}
    for old, val in eq.items():
        if old in EQUALIZER_RENAME:
            renamed[EQUALIZER_RENAME[old]] = val

    def extract_hz(key: str) -> int:
        m = re.search(r"_(\d+)hz$", key)
        return int(m.group(1)) if m else 9999

    sorted_items = sorted(renamed.items(), key=lambda kv: extract_hz(kv[0]))
    return dict(sorted_items)


def get_motor_equalizer_amp() -> Tuple[Dict[str, int], int]:
    """
    Read motor road-awareness equalizer map: {band_name: amplitude}.
    Returns (dict, error_code).
    """
    header = _KVArrayHeader()
    err = ctypes.c_int(0)

    moza.getMotorEqualizerAmp_C(ctypes.byref(header), ctypes.byref(err))

    result: Dict[str, int] = {}
    if header.count > 0 and header.data:
        # Treat data as array of records
        rec_array = ctypes.cast(header.data, ctypes.POINTER(_KVRecord))
        for i in range(header.count):
            rec = rec_array[i]
            if rec.key:
                result[rec.key.decode("utf-8")] = int(rec.value)
    result = normalize_equalizer(result)
    return result, int(err.value)


moza.setMotorEqualizerAmp_C.argtypes = [ctypes.POINTER(_KVArrayHeader)]
moza.setMotorEqualizerAmp_C.restype = ctypes.c_int

# NOTE: Changing the value for 100hz does not work. 
def set_motor_equalizer_amp(bands: Dict[str, int]) -> int:
    """
    Set the values of the motor equalizer.
    bands: dict {band_name: amplitude}
    Example dict:
        bands = {
            "EqualizerAmp7_5":  100,
            "EqualizerAmp13":   100,
            "EqualizerAmp22_5": 100,
            "EqualizerAmp39":   100,
            "EqualizerAmp55":   100,
            "EqualizerAmp100":  100,
        }
    """
    count = len(bands)
    records = (_KVRecord * count)()

    for i, (key, val) in enumerate(bands.items()):
        records[i].value = int(val)
        records[i].key = key.encode("utf-8")

    header = _KVArrayHeader()
    header.count = count
    header.data = ctypes.cast(records, ctypes.c_void_p)
    input_data = ctypes.byref(header)
    print(ctypes.sizeof(header))
    err = moza.setMotorEqualizerAmp_C(input_data)
    return err
