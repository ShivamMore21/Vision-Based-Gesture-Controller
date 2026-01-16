import pyautogui

# Track pressed keys to avoid repeat spam
held_keys = set()

def press(key):
    if key not in held_keys:
        pyautogui.keyDown(key)
        held_keys.add(key)

def release(key):
    if key in held_keys:
        pyautogui.keyUp(key)
        held_keys.remove(key)

def release_all():
    for key in list(held_keys):
        pyautogui.keyUp(key)
    held_keys.clear()


def handle_keyboard(hand_label, fingers):
    """
    RIGHT HAND ONLY – Subway Surfers
    Immediate response (NO debounce)
    """
    if hand_label != "Right":
        return

    # ---------- FORWARD ----------
    if fingers == [1, 1, 1, 1, 1]:
        press("w")
    else:
        release("w")

    # ---------- LEFT ----------
    if fingers == [0, 1, 0, 0, 0]:
        press("a")
    else:
        release("a")

    # ---------- RIGHT ----------
    if fingers == [0, 1, 1, 0, 0]:
        press("d")
    else:
        release("d")

    # ---------- JUMP ----------
    if fingers == [1, 0, 0, 0, 0]:
        pyautogui.press("space")   # tap, not hold

    # ---------- CROUCH / SLIDE ----------
    if fingers == [0, 1, 0, 0, 1]:
        press("s")
    else:
        release("s")

    # ---------- STOP ----------
    if fingers == [0, 0, 0, 0, 0]:
        release_all()
