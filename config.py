import pyautogui

# Screen
SCREEN_W, SCREEN_H = pyautogui.size()

# Safety
pyautogui.FAILSAFE = True

# Stability
SMOOTHING_FACTOR = 1.3
GESTURE_HOLD_TIME = 0.25

# Camera
CAMERA_MARGIN = 80

# Scroll
SCROLL_SPEED = 40
