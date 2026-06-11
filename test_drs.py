import cv2

from ultralytics import YOLO

from detection.tracker import BallTracker
from prediction.trajectory import TrajectoryPredictor
from prediction.lbw import LBWEngine

model = YOLO(
    "models/best.pt"
)

tracker = BallTracker()

predictor = (
    TrajectoryPredictor()
)

lbw = LBWEngine()

cap = cv2.VideoCapture(
    "datasets/sample.mp4"
)

decision = "PROCESSING"

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    detections = []

    for result in results:

        for box in result.boxes:

            x1,y1,x2,y2 = (
                box.xyxy[0].tolist()
            )

            detections.append({
                "bbox":[
                    x1,y1,x2,y2
                ]
            })

    tracker.update(
        detections
    )

    points = (
        tracker.get_positions()
    )

    future = (
        predictor.predict(
            points[-15:]
        )
    )

    if future:

        decision = (
            lbw.evaluate(
                future
            )
        )

    cv2.putText(
        frame,
        decision,
        (50,50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0,0,255),
        2
    )

    cv2.imshow(
        "DRS",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()