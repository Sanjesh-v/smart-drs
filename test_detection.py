from ultralytics import YOLO
import cv2

model = YOLO(
    "models/best.pt"
)

image = cv2.imread(
    "datasets/test.jpg"
)

results = model(image)

annotated = results[0].plot()

cv2.imshow(
    "Detection",
    annotated
)

cv2.waitKey(0)

cv2.destroyAllWindows()