import mediapipe as mp
import numpy as np
import cv2
import urllib.request
import firebase_admin
from firebase_admin import credentials, db

# Initialize Firebase with your credentials
cred = credentials.Certificate("cred.json")
firebase_admin.initialize_app(cred, {'databaseURL': 'https://wow1-d6ee0-default-rtdb.firebaseio.com/'})
ref = db.reference('/gesture/')

BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode
wow = "None"

def print_result(result: GestureRecognizerResult, output_image: mp.Image, timestamp_ms: int):
    if result.gestures:
        FINAL_Output = result.gestures[0][0].category_name
        print('gesture recognition result: {}'.format(FINAL_Output))
        global wow
        wow = FINAL_Output
        ref.update({"string": FINAL_Output})

    else:
        print('gesture recognition result: {}'.format(result.gestures))

# ESP32-CAM URL
url = "http://192.168.155.178/cam-hi.jpg"

# Create a gesture recognition options instance
options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path='gesture_recognizer.task'),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=print_result)

timestamp = 0

with GestureRecognizer.create_from_options(options) as recognizer:
    while True:
        # Fetch image frame from ESP32-CAM
        img_resp = urllib.request.urlopen(url, timeout=10)
        img_arr = np.array(bytearray(img_resp.read()), dtype=np.uint8)
        frame = cv2.imdecode(img_arr, -1)

        timestamp += 1
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)

        # Gesture recognition
        recognizer.recognize_async(mp_image, timestamp)
        ref.update({"string": wow})

        if cv2.waitKey(5) & 0xFF == 27:
            break

cv2.destroyAllWindows()
firebase_admin.delete_app(firebase_admin.get_app())
