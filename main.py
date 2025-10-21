import time
from utils.create_test_window import get_hwnd
from moza_api import core, motor, steering_wheel

core.install()
time.sleep(5)

hwnd = get_hwnd()
time.sleep(1)
print("HWND:", hwnd)

try:
    limit_angle, ingame_limit_angle, err = motor.get_limit_angle()
    print("Limit Angle:", limit_angle, ingame_limit_angle, "Error code:", err)
    
    err = motor.set_limit_angle(360, 360)
    print("setMotorLimitAngle err:", err)
    time.sleep(5)

    limit_angle, ingame_limit_angle, err = motor.get_limit_angle()
    print("Limit Angle:", limit_angle, ingame_limit_angle, "Error code:", err)

    val, err = motor.get_road_sensitivity()
    print("Road sensitivity:", val, "Error code:", err)

    val, err = motor.get_ffb_strength()
    print("FFB strength:", val, "Error code:", err)

    val, err = motor.get_limit_wheel_speed()
    print("Limit wheel speed:", val, "Error code:", err)

    val, err = motor.get_peak_torque()
    print("Peak torque:", val, "Error code:", err)

    err = motor.set_limit_angle(1080, 1080)
    print("setMotorLimitAngle err:", err)
    time.sleep(3)

    print("Move to 0°")
    code = core.move_to(0, 1080, hwnd)
    print("Error:", code)
    time.sleep(5)
    print("Move to +180°")
    code = core.move_to(180, 1080, hwnd)
    print("Error:", code)
    time.sleep(5)
    print("Move to -180°")
    code = core.move_to(-180, 1080, hwnd)
    print("Error:", code)
    time.sleep(5)
    print("Stop")
finally:
    time.sleep(1)
    core.stop()
    time.sleep(1)
    core.remove()
