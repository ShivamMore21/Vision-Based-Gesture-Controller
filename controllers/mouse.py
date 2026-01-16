import pyautogui
from config import SCREEN_W, SCREEN_H, CAMERA_MARGIN, SMOOTHING_FACTOR, SCROLL_SPEED
from utils.helpers import smooth_value, is_stable_gesture

pyautogui.PAUSE = 0

prev_x, prev_y = 0, 0
prev_scroll_y = None


def handle_mouse(hand_label, fingers, lm_list, frame_w, frame_h):
    """
    LEFT HAND ONLY – Desktop Mouse Control
    """
    global prev_x, prev_y, prev_scroll_y

    # 🚫 Safety: ignore non-left hand
    if hand_label != "Left":
        return

    # ================= MOVE CURSOR =================
    if fingers == [0, 1, 0, 0, 0]:
        prev_scroll_y = None

        x, y = lm_list[8]  # index finger tip

        # Clamp to safe camera area
        x = max(CAMERA_MARGIN, min(x, frame_w - CAMERA_MARGIN))
        y = max(CAMERA_MARGIN, min(y, frame_h - CAMERA_MARGIN))

        # Normalize
        norm_x = (x - CAMERA_MARGIN) / (frame_w - 2 * CAMERA_MARGIN)
        norm_y = (y - CAMERA_MARGIN) / (frame_h - 2 * CAMERA_MARGIN)

        # Invert Y for natural movement
        screen_x = int(norm_x * SCREEN_W)
        screen_y = int(norm_y * SCREEN_H)


        # Smooth movement
        dx = screen_x - prev_x
        dy = screen_y - prev_y

        # Dead zone (ignore tiny movements)
        if abs(dx) < 4:
            dx = 0
        if abs(dy) < 4:
            dy = 0

        smooth_x = prev_x + dx / SMOOTHING_FACTOR
        smooth_y = prev_y + dy / SMOOTHING_FACTOR


        prev_x, prev_y = smooth_x, smooth_y
        pyautogui.moveTo(int(smooth_x), int(smooth_y), duration=0)

    # ================= LEFT CLICK =================
    elif fingers == [0, 1, 1, 0, 0]:
        prev_scroll_y = None

        if is_stable_gesture("Left", "LEFT_CLICK"):
            pyautogui.click()

    # ================= RIGHT CLICK =================
    elif fingers == [0, 1, 1, 1, 0]:
        prev_scroll_y = None

        if is_stable_gesture("Left", "RIGHT_CLICK"):
            pyautogui.rightClick()

    # ================= SCROLL =================
    elif fingers == [0, 0, 1, 1, 1]:
        y = lm_list[12][1]  # middle finger tip

        if prev_scroll_y is not None:
            dy = prev_scroll_y - y
            if abs(dy) > 5:  # dead zone
                pyautogui.scroll(int(dy * SCROLL_SPEED))

        prev_scroll_y = y

    else:
        prev_scroll_y = None
