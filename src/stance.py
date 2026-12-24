import numpy as np

from config import KlinchikConfig
from kinematic import matrix_exp, screw
from state import State


def stance_step(leg_index: int, state: State, cfg: KlinchikConfig):
    S = screw(v=np.array([-state.velocity, 0, 0]), w=np.array([0, 0, -state.yaw_rate]))
    T_delta = matrix_exp(S, cfg.DT)

    return T_delta @ state.foot_position[:, leg_index]
