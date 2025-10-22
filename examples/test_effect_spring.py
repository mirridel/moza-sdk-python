from utils.create_test_window import get_hwnd
from moza_api import core, motor
from moza_api.effects.spring_effect import Spring
import time


def run():
    core.install()
    time.sleep(5)

    hwnd = get_hwnd()
    spring = Spring(hwnd=hwnd)

    spring.set_duration(0xFFFF)  # run indefinitely (effect duration = infinite)
    spring.set_offset(0)  # equilibrium point at 0° (center)
    spring.set_positive_coefficient(3000)  # stiffness when turning right
    spring.set_negative_coefficient(3000)  # stiffness when turning left
    spring.set_positive_saturation(10000)  # maximum force applied to the right
    spring.set_negative_saturation(10000)  # maximum force applied to the left
    spring.set_dead_band(0)  # no dead zone around the center

    max_angle, ingame_max_angle, err = motor.get_limit_angle()
    print(max_angle, ingame_max_angle, err)
    time.sleep(1)
    # offset (180 degree)
    degree_to_offset = int((20000 / max_angle) * 180)

    spring.start()
    print("Position 1")
    time.sleep(1)
    spring.set_offset(degree_to_offset)
    time.sleep(5)
    print("Position 2")
    spring.set_offset(-degree_to_offset)
    time.sleep(5)
    print("Position 3")
    spring.set_offset(0)
    time.sleep(5)
    spring.stop()

    core.remove()


if __name__ == "__main__":
    run()
