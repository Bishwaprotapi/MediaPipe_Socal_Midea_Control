import cv2
import asyncio
import requests
from hand_tracker import HandTracker
from websocket_server import broadcast

tracker = HandTracker()

def send_to_backend(gesture):
    try:
        requests.post("http://127.0.0.1:8000/api/save/", json={"gesture": gesture})
    except:
        pass

async def run():
    cap = cv2.VideoCapture(0)

    while True:
        success, img = cap.read()
        gesture = tracker.get_gesture(img)

        await broadcast(gesture)
        send_to_backend(gesture)

        cv2.putText(img, gesture, (20,50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0,255,0), 2)

        cv2.imshow("AI Engine", img)

        if cv2.waitKey(1) == 27:
            break

    cap.release()

asyncio.run(run())