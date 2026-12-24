from config import KlinchikConfig


def calculate_phase_ticks(leg_index: int, ticks: int, cfg: KlinchikConfig):
    return int((ticks + cfg.offset_ticks[leg_index]) % cfg.phase_length_ticks)

def is_in_stance(leg_index: int, ticks: int, cfg: KlinchikConfig):
    phase_ticks = calculate_phase_ticks(leg_index, ticks, cfg)
    return phase_ticks < cfg.stance_ticks
