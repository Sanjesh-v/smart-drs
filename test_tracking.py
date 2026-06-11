import cv2

from ultralytics import YOLO

from detection.tracker import (
    BallTracker
)

model = YOLO(
    "models/best.pt"
)

tracker = BallTracker()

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
                "bbox":[
                    x1,
                    y1,
                    x2,
                    y2
                ]
            })

    point = tracker.update(
        detections
    )

    if point:

        cv2.circle(
            frame,
            point,
            5,
            (0,255,0),
            -1
        )

    cv2.imshow(
        "Tracking",
        frame
    )

    if cv2.waitKey(1) == 27:
        break

cap.release()

cv2.destroyAllWindows()