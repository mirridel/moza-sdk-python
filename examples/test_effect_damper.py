from utils.create_test_window import get_hwnd
from moza_api import core
from moza_api.effects.damper_effect import Damper
import time


def run():
    core.install()
    time.sleep(2)

    hwnd = get_hwnd()
    damper = Damper(hwnd=hwnd)

    damper.set_duration(0xFFFF)
    damper.set_offset(0)
    damper.set_positive_coefficient(4000)
    damper.set_negative_coefficient(4000)
    damper.set_positive_saturation(8000)
    damper.set_negative_saturation(8000)
    damper.set_dead_band(0)

    damper.start()
    print("The damping effect is enabled — the steering wheel feels viscous, resists the speed of rotation")
    time.sleep(10)
    damper.stop()

    core.remove()


if __name__ == "__main__":
    run()
