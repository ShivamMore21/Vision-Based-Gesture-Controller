import cv2

from Hand_Tracking.hand_detector import detect_hands, draw_hands
from gestures.gesture_logic import get_fingers, emergency_exit
from controllers.mouse import handle_mouse
from controllers.keyboard import handle_keyboard


def start_camera():
    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape

        # Reset per frame
        left_data = None
        right_data = None

        result = detect_hands(frame)

        if result.multi_hand_landmarks:
            for i, hand_landmarks in enumerate(result.multi_hand_landmarks):
                hand_label = result.multi_handedness[i].classification[0].label

                lm_list = [
                    (int(lm.x * w), int(lm.y * h))
                    for lm in hand_landmarks.landmark
                ]

                fingers = get_fingers(hand_label, lm_list)
                draw_hands(frame, hand_landmarks)

                if hand_label == "Left":
                    left_data = (fingers, lm_list)
                else:
                    right_data = (fingers, lm_list)

        # 🔥 EXIT CHECK FIRST
        if left_data and right_data:
            if emergency_exit(left_data[0], right_data[0]):
                print("EXIT gesture detected")
                break

        # 🖱️ LEFT HAND → MOUSE
        if left_data:
            fingers, lm_list = left_data
            handle_mouse("Left", fingers, lm_list, w, h)

        # ⌨️ RIGHT HAND → KEYBOARD
        if right_data:
            fingers, _ = right_data
            handle_keyboard("Right", fingers)

        cv2.imshow("Gesture Controller", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()
