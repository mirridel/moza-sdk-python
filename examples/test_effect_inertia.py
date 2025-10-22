from utils.create_test_window import get_hwnd
from moza_api import core
from moza_api.effects.inertia_effect import Inertia
import time


def run():
    core.install()
    time.sleep(2)

    hwnd = get_hwnd()
    inertia = Inertia(hwnd=hwnd)

    inertia.set_duration(0xFFFF)
    inertia.set_offset(0)
    inertia.set_positive_coefficient(5000)
    inertia.set_negative_coefficient(5000)
    inertia.set_positive_saturation(10000)
    inertia.set_negative_saturation(10000)
    inertia.set_dead_band(0)

    inertia.start()
    print("The inertia effect is enabled — the steering wheel resists acceleration")
    time.sleep(10)
    inertia.stop()

    core.remove()


if __name__ == "__main__":
    run()
