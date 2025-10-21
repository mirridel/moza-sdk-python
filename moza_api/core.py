import ctypes

# Downloading the DLL (the path needs to be edited)
_lib = ctypes.WinDLL(".\\MOZA_API_C.dll")

# Methods
_lib.installMozaSDK_C.argtypes = []
_lib.installMozaSDK_C.restype = None

_lib.removeMozaSDK_C.argtypes = []
_lib.removeMozaSDK_C.restype = None

_lib.motorMoveTo_C.argtypes = [ctypes.c_int, ctypes.c_float, ctypes.c_float, ctypes.POINTER(ctypes.c_int),]
_lib.motorMoveTo_C.restype = None

_lib.motorStopMove_C.argtypes = []
_lib.motorStopMove_C.restype = None


def install() -> None:
    """Initialization SDK"""
    _lib.installMozaSDK_C()

def move_to(angle: float, speed: float, hwnd: int) -> int:
    """Start the motor movement"""
    err = ctypes.c_int(0)
    _lib.motorMoveTo_C(hwnd, ctypes.c_float(angle), ctypes.c_float(speed), ctypes.byref(err))
    return err.value

def stop() -> None:
    """Stop the motor movement"""
    _lib.motorStopMove_C()

def remove() -> None:
    """Deleting SDK"""
    _lib.removeMozaSDK_C()
