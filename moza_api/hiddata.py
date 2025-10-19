import ctypes
from dataclasses import dataclass

# Загружаем DLL (путь можно скорректировать)
moza = ctypes.WinDLL("C:\\Dev\\Projects\\Python\\something_lab2\\SDK_Python\\MOZA_API_C.dll")

# Заглушки для вспомогательных типов (замени на реальные определения из SDK!)
class HIDButton(ctypes.Structure):
    _fields_ = [("state", ctypes.c_uint8)]

class HIDRocker(ctypes.Structure):
    _fields_ = [("value", ctypes.c_int16)]

class HIDKnob(ctypes.Structure):
    _fields_ = [("value", ctypes.c_int16)]

class HIDMultiSegmentKnob(ctypes.Structure):
    _fields_ = [("value", ctypes.c_int16)]

class GEAR(ctypes.c_int):
    pass

# Основная структура HIDData
@dataclass
class HIDData(ctypes.Structure):
    _fields_ = [
        ("fSteeringWheelAngle", ctypes.c_float),
        ("fSteeringWheelVelocity", ctypes.c_float),
        ("fSteeringWheelAcceleration", ctypes.c_float),

        ("steeringWheelAxle", ctypes.c_int16),
        ("clutchSynthesisShaft", ctypes.c_int16),
        ("clutchIndependentShaftL", ctypes.c_int16),
        ("clutchIndependentShaftR", ctypes.c_int16),
        ("throttle", ctypes.c_int16),
        ("clutch", ctypes.c_int16),
        ("brake", ctypes.c_int16),
        ("handbrake", ctypes.c_int16),

        ("buttons", HIDButton * 128),

        ("leftRocker5_8", HIDRocker),
        ("rightRocker9_12", HIDRocker),

        ("knobL45_46", HIDKnob),
        ("knobR47_48", HIDKnob),

        ("multiSegmentKnob26_27or53_64", HIDMultiSegmentKnob),
        ("multiSegmentKnob28_29or65_76", HIDMultiSegmentKnob),
        ("multiSegmentKnob30_31or77_88", HIDMultiSegmentKnob),
        ("multiSegmentKnob39_40or89_100", HIDMultiSegmentKnob),
        ("multiSegmentKnob43_44or101_112", HIDMultiSegmentKnob),

        ("shift", GEAR),
        ("buttonHandbrake", ctypes.c_bool),
    ]

    # Привязка функции
moza.getHIDData_C.argtypes = [ctypes.POINTER(ctypes.c_int)]  # err (out)
moza.getHIDData_C.restype = ctypes.POINTER(HIDData)

def get_hid_data():
    """
    Получить HID‑данные за текущий цикл.
    Возвращает (HIDData, код ошибки).
    """
    err = ctypes.c_int(0)
    ptr = moza.getHIDData_C(ctypes.byref(err))
    if not ptr:
        return None, err.value
    return ptr.contents, err.value
