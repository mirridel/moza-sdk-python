"""
core.py — базовые обёртки над Moza SDK (C API) для Python.

Функции:
    install()  — инициализация SDK
    remove()   — деинициализация SDK
    move_to()  — поворот руля на угол с заданной скоростью
    stop()     — остановка движения
"""

import ctypes
import time
import os

# Загружаем DLL (путь можно скорректировать)
moza = ctypes.WinDLL("C:\\Dev\\Projects\\Python\\something_lab2\\SDK_Python\\MOZA_API_C.dll")

# Определяем типы аргументов и возвращаемых значений
moza.installMozaSDK_C.argtypes = []
moza.installMozaSDK_C.restype = None

moza.removeMozaSDK_C.argtypes = []
moza.removeMozaSDK_C.restype = None

# motorMoveTo(HWND hwnd, float angle, float speed, ERRORCODE* err)
moza.motorMoveTo_C.argtypes = [ctypes.c_void_p, ctypes.c_float, ctypes.c_float, ctypes.POINTER(ctypes.c_int)]
moza.motorMoveTo_C.restype = None

moza.motorStopMove_C.argtypes = []
moza.motorStopMove_C.restype = None

# Получаем HWND консольного окна
GetConsoleWindow = ctypes.windll.kernel32.GetConsoleWindow
GetConsoleWindow.restype = ctypes.c_void_p
_hwnd = GetConsoleWindow()


def install() -> None:
    """Инициализация SDK"""
    moza.installMozaSDK_C()


def remove() -> None:
    """Деинициализация SDK"""
    moza.removeMozaSDK_C()
