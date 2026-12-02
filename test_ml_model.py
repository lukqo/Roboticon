import cv2
import sys

sys.path.append(".")

from vision.detector import HandDetector
from ml.predict_nn_model import GestureNNModel

# ==========================================
# INIT
# ==========================================

detector = HandDetector()

model = GestureNNModel()

cap = cv2.VideoCapture(0)

# ==========================================
# LOOP
# ==========================================

while True:

    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    hand = detector.detect(frame)

    if hand:

        detector.draw_landmarks(
            frame,
            hand
        )

        # ==========================================
        # CONVERTIR LANDMARKS
        # ==========================================

        landmark_list = []

        for landmark in hand:

            landmark_list.extend([
                landmark.x,
                landmark.y,
                landmark.z
            ])

        # ==========================================
        # PREDICCIÓN
        # ==========================================

        prediction = model.predict(
            landmark_list
        )

        # ==========================================
        # UI
        # ==========================================

        cv2.putText(
            frame,
            f"ML: {prediction}",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    # ==========================================
    # SHOW
    # ==========================================

    cv2.imshow(
        "ML Gesture Recognition",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

# ==========================================
# CLOSE
# ==========================================

cap.release()

cv2.destroyAllWindows()