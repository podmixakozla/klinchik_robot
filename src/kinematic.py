import numpy as np
from numpy._core import atan2

from config import KlinchikConfig


def vector_near_zero(vector: np.ndarray) -> bool:
    return bool(np.linalg.norm(vector) < 1e-6)

def screw(w: np.ndarray | None = None, q: np.ndarray | None = None, v: np.ndarray | None = None) -> np.ndarray:
    if v is None:
        if w is None:
            raise ValueError("w and v can not be zero at the same time")
        if q is None:
            raise ValueError("q is not provided")
        v = -np.cross(w, q)

    if w is None:
        w = np.zeros(3)

    screw = np.hstack((w, v))
    return screw



def skew(w: np.ndarray) -> np.ndarray:
    return np.array([
        [0, -w[2], w[1]],
        [w[2], 0, -w[0]],
        [-w[1], w[0], 0]
    ])

def matrix_exp(screw: np.ndarray, theta: float) -> np.ndarray:
    w = screw[:3]
    v = screw[3:]

    T = np.eye(4)

    if vector_near_zero(w):
        T[:3, 3] = v * theta

        return T

    w_norm = np.linalg.norm(w)
    w = w / w_norm
    v = v / w_norm
    theta = theta * w_norm

    I = np.eye(3)
    w_mat = skew(w)
    w_sq = w_mat @ w_mat

    R = I + np.sin(theta) * w_mat + (1 - np.cos(theta)) * w_sq
    p = (I * theta + (1 - np.cos(theta)) * w_mat + (theta - np.sin(theta)) * w_sq) @ v

    T[:3, :3] = R
    T[:3, 3] = p

    return T

def matrix_exp_product(screw_list: list, theta_list: list) -> np.ndarray:
    matrix_product = np.eye(4)

    for S, theta in zip(screw_list, theta_list):
        matrix_product = matrix_product @ matrix_exp(S, theta)

    return matrix_product


def forward_kinematic_space(M: np.ndarray, screw_list: list, theta_list: list) -> np.ndarray:
    return matrix_exp_product(screw_list, theta_list) @ M

def forward_kinematic_body(M: np.ndarray, screw_list: list, theta_list: list) -> np.ndarray:
    return M @ matrix_exp_product(screw_list, theta_list)

def inverse_kinematic(x: float, y: float, z_lift: float, cfg: KlinchikConfig) -> tuple[float, float]:
    coxa_theta = np.clip(atan2(y, x), cfg.COXA_MIN_RAD, cfg.COXA_MAX_RAD)

    tibia_lift = np.clip(1 - z_lift / cfg.TIBIA_LENGTH, 0, 1)
    tibia_theta = np.clip(-np.acos(tibia_lift), cfg.TIBIA_MIN_RAD, cfg.TIBIA_MAX_RAD)

    return coxa_theta, tibia_theta

def four_legs_inverse_kinematic(foot_targets: np.ndarray, cfg: KlinchikConfig) -> np.ndarray:
    angle_targets = np.zeros((2, 4))

    for i in range(4):
        foot_offset = foot_targets[:2, i] - cfg.COXA_ORIGINS[:2, i]

        angle = -cfg.COXA_ANGLES[i]

        x = np.cos(angle) * foot_offset[0] - np.sin(angle) * foot_offset[1]
        y = np.sin(angle) * foot_offset[0] + np.cos(angle) * foot_offset[1]
        z_lift = foot_targets[2, i]

        angle_targets[:, i] = inverse_kinematic(x, y, z_lift, cfg)

    return angle_targets









# M = np.array([
#     [1, 0, 0, 9.5],
#     [0, 1, 0, 0],
#     [0, 0, 1, 0],
#     [0, 0, 0, 1]
# ])
#
# w = np.array([0, 0, 1])
# q = np.array([-4.5, 0, 0])
# S = screw(w, q)
#
# T = forward_kinematic_space(M, [S], [np.pi /4])
# print(T)
#
# v_new = T[:3, 3]
#
# print(inverse_kinematic(v_new[0], v_new[1], KlinchikConfig()))
