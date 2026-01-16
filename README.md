Hand Gesture Recognition System
______________________________________________________________________________________________________________

1] Overview

This project is a real-time Hand Gesture Recognition system built using computer vision techniques.
It detects hand gestures through a webcam and maps them to predefined actions or labels.

The main goal of this project is to understand how machines can interpret human hand movements using image processing and basic machine learning concepts.
______________________________________________________________________________________________________________

2] Key Features

   1) Real-time hand tracking using MediaPipe

   2) Two-hand simultaneous control

     > Right hand → Keyboard

     > Left hand → Mouse

   3) Smooth mouse movement with low latency

   4) Custom gesture mapping for games

   5) Emergency exit gesture for safety

   6) Modular, clean project structure

   7) Beginner-friendly & extensible design
______________________________________________________________________________________________________________

3] Project Structure

    project-root/
    │
    ├── main.py                     # Entry point
    ├── config.py                   # Global configuration
    │
    ├── camera/
    │   └── camera.py               # Main camera loop
    │
    ├── Hand_Tracking/
    │   └── hand_detector.py        # MediaPipe hand detection
    │
    ├── gestures/
    │   └── gesture_logic.py        # Finger & exit gesture logic
    │
    ├── controllers/
    │   ├── keyboard.py             # Keyboard control (Right hand)
    │   └── mouse.py                # Mouse control (Left hand)
    │
    ├── utils/
    │   └── helpers.py              # Utility & stability helpers
    │
    ├── requirements.txt
    └── README.md
______________________________________________________________________________________________________________

4] Gesture Controls (Current Mapping)

1) Right Hand → Keyboard 

Action	                Gesture	                  Finger Pattern [T I M R P]
Run Forward           	All fingers open	        [1 1 1 1 1]
Move Left	              Index finger            	[0 1 0 0 0]
Move Right	            Index + Middle	          [0 1 1 0 0]
Jump	                  Thumb only              	[1 0 0 0 0]
Slide / Crouch	        Index + Pinky            	[0 1 0 0 1]
Stop                   	Fist                    	[0 0 0 0 0]

>Keyboard response is instant (no debounce) for smooth gameplay.

2) Left Hand → Mouse

Action	                Gesture	                   Finger Pattern
Move Cursor	            Index finger	             [0 1 0 0 0]
Left Click	            Index + Middle	           [0 1 1 0 0]
Right Click           	Index + Middle + Ring	     [0 1 1 1 0]
Scroll Up / Down	      Middle + Ring + Pinky	     [0 0 1 1 1]

>Cursor movement is smoothed and optimized to reduce lag.

______________________________________________________________________________________________________________

5] Exit & Safety

Method	                              Action
Victory sign on both hands            Exit program
ESC key	                              Exit program
Mouse to top-left corner            	PyAutoGUI failsafe
______________________________________________________________________________________________________________

6] Installation & Setup

  1) Clone the Repository
      git clone https://github.com/your-username/your-repo-name.git
      cd your-repo-name

  2) Create Virtual Environment
      python -m venv venv

  3) Activate it (Windows):
      venv\Scripts\activate

  4) Install Dependencies
      pip install -r requirements.txt

    requirements.txt:
      opencv-python
      mediapipe
      pyautogui
      numpy
______________________________________________________________________________________________________________

7] How to Run

  1) Always run from the project root
        python main.py

  2) Do NOT run individual files like camera.py
______________________________________________________________________________________________________________

8] Usage Tips

    Ensure good lighting

    Keep hands fully inside the camera frame

    Avoid excessive finger shaking

    Start with slow movements

    Adjust sensitivity in config.py if needed
______________________________________________________________________________________________________________

9] Configuration

    You can tweak the system in config.py:

    Cursor smoothing

    Gesture hold timing

    Scroll speed

    Camera margins
______________________________________________________________________________________________________________

10] Future Improvements

    Game-specific gesture profiles

    Gesture calibration UI

    On-screen HUD (FPS, active gesture)

    Gesture customization via config

    Voice + gesture hybrid control
______________________________________________________________________________________________________________

11] What You Learn From This Project

    OpenCV fundamentals

    MediaPipe hand landmarks

    Real-time computer vision

    Human–Computer Interaction (HCI)

    System automation with Python

    Modular software design

    Debugging real-time pipelines
______________________________________________________________________________________________________________

12] Playable Online Games (Gesture Friendly)
 
  1) Endless Runner / Action

      Subway Surfers – Poki

      Temple Run 2 – Browser

      Slope – Poki

  2) Platform / Parkour

      Parkour Block – Poki

     Fireboy and Watergirl – Poki

  3) One-Click / Casual

      Stickman Hook – Poki

      Stack – Poki

  4) Puzzle / Logic

      2048 – Poki

      Cut the Rope – Browser
