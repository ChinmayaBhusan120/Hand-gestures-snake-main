import cv2
import mediapipe as mp

class HandDetector:
    def __init__(self):
        self.mpHands = mp.solutions.hands
        self.hands = self.mpHands.Hands(max_num_hands=2)
        self.mpDraw = mp.solutions.drawing_utils
        self.prev_x = 0
        self.prev_y = 0
        self.alpha = 0.2  # less smoothing for instant response
        self.results = None

    def find_hand(self, img):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        self.results = self.hands.process(imgRGB)

        if self.results.multi_hand_landmarks:
            for handLms in self.results.multi_hand_landmarks:
                self.mpDraw.draw_landmarks(
                    img, handLms, self.mpHands.HAND_CONNECTIONS,
                    self.mpDraw.DrawingSpec(color=(255,255,255), thickness=2, circle_radius=3),
                    self.mpDraw.DrawingSpec(color=(255,255,255), thickness=2)
                )
        return img

    def get_finger_direction(self):
        if not self.results.multi_hand_landmarks:
            return None

        lm = self.results.multi_hand_landmarks[0].landmark[8]  # index finger tip
        wrist = self.results.multi_hand_landmarks[0].landmark[0]

        smooth_x = self.alpha * self.prev_x + (1 - self.alpha) * lm.x
        smooth_y = self.alpha * self.prev_y + (1 - self.alpha) * lm.y
        self.prev_x, self.prev_y = smooth_x, smooth_y

        dx = smooth_x - wrist.x
        dy = smooth_y - wrist.y

        if abs(dx) > abs(dy):
            return "RIGHT" if dx > 0 else "LEFT"
        else:
            return "DOWN" if dy > 0 else "UP"

    def get_hand_count(self):
        if self.results.multi_hand_landmarks:
            return len(self.results.multi_hand_landmarks)
        return 0
