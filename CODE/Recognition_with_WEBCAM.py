import mediapipe as mp
import cv2
import firebase_admin
from firebase_admin import credentials, db

# Initialize Firebase with your credentialsi
cred = credentials.Certificate("cred.json")
firebase_admin.initialize_app(cred, {'databaseURL': 'https://wow1-d6ee0-default-rtdb.firebaseio.com/'})
ref = db.reference('/gesture/')

BaseOptions = mp.tasks.BaseOptions
GestureRecognizer = mp.tasks.vision.GestureRecognizer
GestureRecognizerOptions = mp.tasks.vision.GestureRecognizerOptions
GestureRecognizerResult = mp.tasks.vision.GestureRecognizerResult
VisionRunningMode = mp.tasks.vision.RunningMode
wow = "None"
# Create a image segmenter instance with the live stream mode:
def print_result(result: GestureRecognizerResult, output_image: mp.Image, timestamp_ms: int):
    # cv2.imshow('Show', output_image.numpy_view())
    # imright = output_image.numpy_view()

    if result.gestures:
        FINAL_Output = result.gestures[0][0].category_name
        print('gesture recognition result: {}'.format(FINAL_Output))
        global wow
        wow = FINAL_Output
        ref.update({"string": FINAL_Output})

    else:
        print('gesture recognition result: {}'.format(result.gestures))
    # cv2.imwrite('somefile.jpg', imright)

url = ""
video = cv2.VideoCapture(0)

options = GestureRecognizerOptions(
    base_options=BaseOptions(model_asset_path='gesture_recognizer.task'),
    running_mode=VisionRunningMode.LIVE_STREAM,
    result_callback=print_result)

timestamp = 0

with GestureRecognizer.create_from_options(options) as recognizer:
    # The recognizer is initialized. Use it here.
    while video.isOpened():
        # Capture frame-by-frame
        ret, frame = video.read()

        if not ret:
            print("Ignoring empty frame")
            break

        timestamp += 1
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame)
        # Send live image data to perform gesture recognition
        # The results are accessible via the `result_callback` provided in
        # the `GestureRecognizerOptions` object.
        # The gesture recognizer must be created with the live stream mode.
        recognizer.recognize_async(mp_image, timestamp)  # Update result

        ref.update({"string": wow})

        if cv2.waitKey(5) & 0xFF == 27:
            break

video.release()
cv2.destroyAllWindows()

# Disconnect from Firebase when done
firebase_admin.delete_app(firebase_admin.get_app())
