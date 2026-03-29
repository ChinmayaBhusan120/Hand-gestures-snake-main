Hand Gesture Controlled Snake Game 🐍✋
Overview

This project is a modern take on the classic Nokia Snake game, controlled entirely by hand gestures using computer vision.

      It uses:

OpenCV and MediaPipe for hand detection

Pygame for game logic and graphics

Gesture smoothing and stability for professional gameplay

Two-hand speed boost for dynamic control

Eat and Game Over sounds for real game feel

Demo-ready and interview-friendly project that showcases AI-style gesture control and real-time interaction.

Features

Hand gesture control: Move the snake using index finger direction

Gesture smoothing: Snake follows stable, smooth finger movement

Gesture stability: Ignores small shakes to prevent jitter

Two-hand speed boost: Use two hands to increase game speed

Snake skeleton overlay: Visual lines show hand joints and connections

Score display: Current score visible on the screen

Sound effects: Eat food and game over sounds

Restart: Press R to restart after game over

Project Structure
hand-gesture-snake/
│
├── main.py              # Main loop: hand gestures + game
├── hand_tracking.py     # Hand detection + gesture smoothing
├── snake_game.py        # Snake game logic, sounds, score
├── assets/              # Game sounds
│   ├── eat.wav
│   └── game_over.wav
├── requirements.txt     # Python dependencies
└── README.md

Installation

Clone the repo:

git clone <your-repo-link>
cd hand-gesture-snake


Install dependencies:

pip install -r requirements.txt


Requirements file includes:

opencv-python
mediapipe
pygame
numpy




   Usage

Run the game:

python main.py


Control the snake with your hand gestures in front of the webcam

Use one hand → normal speed

Use two hands → speed boost

Press R to restart the game after a game over

Press ESC to exit

          Why This Project is Impressive

.Shows real-time computer vision integration

.Implements AI-style gesture smoothing and filtering

.Includes sound effects and score tracking for polished gameplay

.Professional enough for interview demos or GitHub portfolio

         Future Improvements

.Add face box overlay for demo HUD effect

.Add power-ups or levels

.Integrate webcam feed in a GUI window with controls
