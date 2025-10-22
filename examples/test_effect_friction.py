from utils.create_test_window import get_hwnd
from moza_api import core
from moza_api.effects.friction_effect import Friction
import time


def run():
    core.install()
    time.sleep(2)

    hwnd = get_hwnd()
    friction = Friction(hwnd=hwnd)

    friction.set_duration(0xFFFF)
    friction.set_offset(0)
    friction.set_positive_coefficient(10000)
    friction.set_negative_coefficient(10000)
    friction.set_positive_saturation(10000)
    friction.set_negative_saturation(10000)
    friction.set_dead_band(0)

    friction.start()
    print("The friction effect is enabled — the steering wheel resists movement")
    time.sleep(10)
    friction.stop()

    core.remove()


if __name__ == "__main__":
    run()
