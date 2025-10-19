import win32gui
import win32con

def wndproc(hwnd, msg, wparam, lparam):
    return win32gui.DefWindowProc(hwnd, msg, wparam, lparam)

def get_hwnd():
    wc = win32gui.WNDCLASS()
    wc.lpfnWndProc = wndproc
    wc.lpszClassName = "TestWindowClass"
    class_atom = win32gui.RegisterClass(wc)

    raw_hwnd = win32gui.CreateWindow(
        class_atom,
        "Test Game Window",                # Заголовок окна
        win32con.WS_OVERLAPPEDWINDOW,
        100, 100, 800, 600,
        0, 0, 0, None
    )

    # Показать и активировать окно
    win32gui.ShowWindow(raw_hwnd, win32con.SW_SHOW)
    win32gui.SetForegroundWindow(raw_hwnd)

    # Проверим валидность
    if not win32gui.IsWindow(raw_hwnd):
        raise RuntimeError("Созданный HWND недействителен")

    return raw_hwnd