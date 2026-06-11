import cv2
import numpy as np


class BallTracker:

    def __init__(self):

        self.positions = []

        self.kalman = cv2.KalmanFilter(
            4,
            2
        )

        self.kalman.measurementMatrix = np.array(
            [
                [1,0,0,0],
                [0,1,0,0]
            ],
            np.float32
        )

        self.kalman.transitionMatrix = np.array(
            [
                [1,0,1,0],
                [0,1,0,1],
                [0,0,1,0],
                [0,0,0,1]
            ],
            np.float32
        )

        self.kalman.processNoiseCov = (
            np.eye(4, dtype=np.float32)
            * 0.03
        )

    def update(self, detections):

        if not detections:
            return None

        x1, y1, x2, y2 = (
            detections[0]["bbox"]
        )

        cx = np.float32(
            (x1 + x2) / 2
        )

        cy = np.float32(
            (y1 + y2) / 2
        )

        measurement = np.array(
            [
                [cx],
                [cy]
            ],
            np.float32
        )

        self.kalman.correct(
            measurement
        )
        
        prediction = self.kalman.predict()

        px = int(prediction[0].item())
        py = int(prediction[1].item())

        self.positions.append(
        (px, py)
        )

        return (px, py)

    def get_positions(self):

        return self.positions
    
    def get_latest_points(
    self,
    n=15
     ):

     return self.positions[-n:]