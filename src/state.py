from dataclasses import dataclass, field

import numpy as np


@dataclass
class State:
    foot_position: np.ndarray = field(default_factory=lambda: np.array([
        [0.0, 0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0, 0.0],
        [1.0, 1.0, 1.0, 1.0]
    ]))

    velocity: float = 0.0
    yaw_rate: float = 0.0

    ticks: int = 0

    swing_start: np.ndarray = field(default_factory=lambda: np.zeros((4, 4)))
    swing_end: np.ndarray = field(default_factory=lambda: np.zeros((4, 4)))
