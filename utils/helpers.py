import time
from config import GESTURE_HOLD_TIME

# Separate gesture states per hand
gesture_state = {
    "Left": {"last": None, "time": 0},
    "Right": {"last": None, "time": 0},
}

def smooth_value(prev, current, factor):
    return prev + (current - prev) / factor


def is_stable_gesture(hand, gesture):
    """
    hand: 'Left' or 'Right'
    gesture: string label
    """
    now = time.time()
    state = gesture_state[hand]

    if gesture != state["last"]:
        state["last"] = gesture
        state["time"] = now
        return False

    return (now - state["time"]) >= GESTURE_HOLD_TIME
