from dataclasses import dataclass, field

import numpy as np


@dataclass(frozen=True)
class KlinchikConfig:
    COXA_LENGTH: float = 0.03749
    TIBIA_LENGTH: float = 0.0470

    COXA_MIN_RAD: float = -np.deg2rad(35)
    COXA_MAX_RAD: float = np.deg2rad(35)

    TIBIA_MIN_RAD: float = -np.deg2rad(90)
    TIBIA_MAX_RAD: float = np.deg2rad(10)

    Z_MAX_HIGH: float = 0.012 # or 0.015

    COXA_ORIGINS: np.ndarray = field(default_factory=lambda: np.array([
        [0.0242, 0.0242, -0.0242, -0.0242],
        [-0.0254, 0.0254, -0.0254, 0.0254]
    ]))
    COXA_ANGLES: np.ndarray = field(default_factory=lambda : np.deg2rad([-45, 45, -135, 135]))

    TIBIA_OFFSET_Z: float = -0.01439

    PHASE_LENGTH: float = 0.5

    STANCE_RATIO: float = 0.7

    PHASE_OFFSET: tuple[float, float, float, float] = (0, 0.5, 0.5, 0)

    RAIBERT_SWING_COEFF: float = 0.5

    DT: float = 0.01

    @property
    def phase_length_ticks(self):
        return int(self.PHASE_LENGTH / self.DT)

    @property
    def stance_ticks(self):
        return int(self.phase_length_ticks * self.STANCE_RATIO)

    @property
    def swing_ticks(self):
        return self.phase_length_ticks - self.stance_ticks

    @property
    def offset_ticks(self):
        return tuple(int(self.phase_length_ticks * offset) for offset in self.PHASE_OFFSET)

    @property
    def default_stance(self):
        x = self.COXA_ORIGINS[0] + self.COXA_LENGTH * np.cos(self.COXA_ANGLES)
        y = self.COXA_ORIGINS[1] + self.COXA_LENGTH * np.sin(self.COXA_ANGLES)

        return np.vstack([x, y, np.zeros(4), np.ones(4)])
