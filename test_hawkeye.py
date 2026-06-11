import cv2

from ultralytics import YOLO

from detection.tracker import BallTracker
from prediction.trajectory import TrajectoryPredictor

model = YOLO("models/best.pt")

tracker = BallTracker()
predictor = TrajectoryPredictor()

cap = cv2.VideoCapture(
    "datasets/sample.mp4"
)

while True:

    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    detections = []

    for result in results:

        for box in result.boxes:

            x1, y1, x2, y2 = (
                box.xyxy[0].tolist()
            )

            detections.append({
                "bbox":[x1,y1,x2,y2]
            })

    tracker.update(detections)

    points = tracker.get_positions()

    # Historical path
    for point in points:

        cv2.circle(
            frame,
            point,
            3,
            (0,255,0),
            -1
        )

    future = predictor.predict(
        points[-15:]
    )

    # Predicted path
    for point in future:

        cv2.circle(
            frame,
            point,
            3,
            (0,0,255),
            -1
        )

    cv2.line(
    frame,
    (1100,220),
    (1100,450),
    (255,0,0),
    4
)
    
    cv2.imshow(
        "Smart DRS",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()