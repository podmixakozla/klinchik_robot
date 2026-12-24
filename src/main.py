from numpy.core.numeric import deg2rad

from config import KlinchikConfig
from controller import Controller
from sim import run_sim
from state import State


def main():
    cfg = KlinchikConfig()
    state = State(yaw_rate=deg2rad(30), foot_position=cfg.default_stance)
    controller = Controller(cfg)

    run_sim(controller, state, cfg)

if __name__ == "__main__":
    main()
