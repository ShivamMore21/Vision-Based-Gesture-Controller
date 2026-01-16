def get_fingers(hand_label, lm_list):
    fingers = []

    # Thumb (hand-specific)
    if hand_label == "Left":
        fingers.append(1 if lm_list[4][0] > lm_list[3][0] else 0)
    else:
        fingers.append(1 if lm_list[4][0] < lm_list[3][0] else 0)

    # Other fingers
    for tip in [8, 12, 16, 20]:
        fingers.append(1 if lm_list[tip][1] < lm_list[tip - 2][1] else 0)

    return fingers


def emergency_exit(left_fingers, right_fingers):
    """
    Exit when BOTH hands show Victory sign ✌️
    """
    victory = [0, 1, 1, 0, 0]
    return left_fingers == victory and right_fingers == victory
