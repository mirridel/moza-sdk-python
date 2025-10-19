import time
from utils.create_test_window import get_hwnd
from moza_api import core, motor, steering_wheel

core.install()
time.sleep(5)

hwnd = get_hwnd()
time.sleep(1)
print("HWND созданного окна:", hwnd)

try:
    # Переименованный и отсортированный словарь
    bands = {
        "EqualizerAmp100":  0,
        "EqualizerAmp55":   100,
    }

    err = motor.set_motor_equalizer_amp(bands)
    time.sleep(1)
    print("err: ", err)

    eq, err = motor.get_motor_equalizer_amp()
    if err == 0:
        print("Equalizer bands:")
        for name, val in eq.items():
            print(f"  {name}: {val}")
    else:
        print("Ошибка SDK:", err)

    """
    # Чтение параметров мотора
    val, err = motor.get_ffb_strength()
    print("get_ffb_strength: ", val, err)

    err = motor.set_ffb_strength(85)
    print("set_ffb_strength: ", err)
    time.sleep(0.1)

    val, err = motor.get_ffb_strength()
    print("get_ffb_strength: ", val, err)
    """
    

    """
    err = motor.soft_reboot()
    print("soft_reboot: ", err)
    time.sleep(10)
    
    val, err = motor.get_ffb_strength()
    print("get_ffb_strength: ", val, err)
    """



    """
    min_angle, max_angle, err = motor.get_limit_angle()
    print("Limit Angle:", min_angle, max_angle, "Error code:", err)
    
    err = motor.set_limit_angle(360, 360)
    print("setMotorLimitAngle err:", err)
    time.sleep(5)

    min_angle, max_angle, err = motor.get_limit_angle()
    print("Limit Angle:", min_angle, max_angle, "Error code:", err)

    val, err = motor.get_road_sensitivity()
    print("Road sensitivity:", val, "Error code:", err)

    val, err = motor.get_ffb_strength()
    print("FFB strength:", val, "Error code:", err)

    val, err = motor.get_limit_wheel_speed()
    print("Limit wheel speed:", val, "Error code:", err)

    val, err = motor.get_peak_torque()
    print("Peak torque:", val, "Error code:", err)

    print("0°")
    code = core.motor_move_to(0, 180)
    print("Код ошибки:", code)
    time.sleep(5)
    print("Поворот на +400°")
    code = core.motor_move_to(180, 180)
    print("Код ошибки:", code)
    time.sleep(5)
    print("Поворот на -400°")
    code = core.motor_move_to(-180, 180)
    print("Код ошибки:", code)
    time.sleep(5)
    print("Остановка")
    core.stop()
    time.sleep(5)"""
finally:
    core.remove()
