import numpy as np

from config import KlinchikConfig
from kinematic import matrix_exp, screw
from state import State


def raibert_swing_step(leg_index: int, subphase_ticks: int, state: State, cfg: KlinchikConfig):
    if subphase_ticks == 0:
        state.swing_start[:, leg_index] = state.foot_position[:, leg_index].copy()

        S_end = screw(v=np.array([cfg.RAIBERT_SWING_COEFF * state.velocity, 0, 0]), w=np.array([0, 0, cfg.RAIBERT_SWING_COEFF * state.yaw_rate]))
        state.swing_end[:, leg_index] = matrix_exp(S_end, cfg.stance_ticks * cfg.DT) @ cfg.default_stance[:, leg_index]

    swing_prog = subphase_ticks / (cfg.swing_ticks - 1)
    s = 3 * swing_prog**2 - 2 * swing_prog**3
    new_foot_position = state.swing_start[:, leg_index] + s * (state.swing_end[:, leg_index] - state.swing_start[:, leg_index])
    new_foot_position[2] = cfg.Z_MAX_HIGH * np.sin(np.pi * swing_prog)**2

    return new_foot_position
