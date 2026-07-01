import cv2
import mediapipe as mp

class HandTracker:
    def __init__(self):
        self.hands = mp.solutions.hands.Hands()

    def get_gesture(self, img):
        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = self.hands.process(imgRGB)

        if not results.multi_hand_landmarks:
            return "none"

        hand = results.multi_hand_landmarks[0]

        thumb_tip = hand.landmark[4]
        thumb_ip = hand.landmark[3]

        if thumb_tip.y < thumb_ip.y:
            return "like"

        return "none"