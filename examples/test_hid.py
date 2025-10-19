import time
from moza_api import core, hiddata

core.install()
time.sleep(5)

data: hiddata.HIDData = None

try:
    while True:
        data, err = hiddata.get_hid_data()
        if err == 0:
            print("Steering:", data.fSteeringWheelAngle)
            print("throttle:", data.throttle)
            print("throttle:", data.brake)
        else:
            print("getHIDData error:", err)
        time.sleep(0.01)  # 10 ms
finally:
    time.sleep(5)
    core.remove()