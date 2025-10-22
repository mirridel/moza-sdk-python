import time
from moza_api import core, hiddata


def run(delay: int = 0.05):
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
            time.sleep(delay)
    finally:
        time.sleep(5)
        core.remove()


if __name__ == "__main__":
    run()
