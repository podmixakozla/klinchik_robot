from config import KlinchikConfig
from gaits import calculate_phase_ticks, is_in_stance
from kinematic import four_legs_inverse_kinematic
from stance import stance_step
from state import State
from swing import raibert_swing_step


class Controller:
    def __init__(self, cfg: KlinchikConfig):
        self.cfg = cfg

    def take_step(self, state: State):
        for i in range(4):
            if is_in_stance(i, state.ticks, self.cfg):
                state.foot_position[:, i] = stance_step(i, state, self.cfg)
            else:
                subphase_ticks = calculate_phase_ticks(i, state.ticks, self.cfg) - self.cfg.stance_ticks
                state.foot_position[:, i] = raibert_swing_step(i, subphase_ticks, state, self.cfg)

        state.ticks += 1

        return four_legs_inverse_kinematic(state.foot_position, self.cfg)
