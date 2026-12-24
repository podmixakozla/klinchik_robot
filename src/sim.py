import time

import mujoco
import mujoco.viewer

from config import KlinchikConfig
from controller import Controller
from state import State


def run_sim(controller: Controller, state: State, cfg: KlinchikConfig):
    model = mujoco.MjModel.from_xml_path("models/model.xml")
    data = mujoco.MjData(model)

    physics_step = round(cfg.DT / model.opt.timestep)

    with mujoco.viewer.launch_passive(model, data) as viewer:
        next_tick = time.perf_counter()

        while viewer.is_running():
            angles = controller.take_step(state)
            data.ctrl[:] = angles.flatten(order="F")

            for _ in range(physics_step):
                mujoco.mj_step(model, data)

            viewer.sync()

            next_tick += cfg.DT
            sleep_time = next_tick - time.perf_counter()
            if sleep_time > 0:
                time.sleep(sleep_time)
