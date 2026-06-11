from ultralytics import YOLO


class BallDetector:

    def __init__(self, model_path):
        self.model = YOLO(model_path)

    def detect(self, frame):

        results = self.model(frame)

        detections = []

        for result in results:

            for box in result.boxes:

                x1, y1, x2, y2 = box.xyxy[0].tolist()
                confidence = float(box.conf[0])

                detections.append({
                    "bbox": [x1, y1, x2, y2],
                    "confidence": confidence
                })

        return detections