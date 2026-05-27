from ultralytics import YOLO
import cv2

model = YOLO("models/best.pt")



def detect_gauge(img_path):
    img = cv2.imread(img_path)
    results = model(img_path)

    boxes = results[0].boxes

    best_box = max(
        boxes,
        key=lambda x: (x.xyxy[0][2] - x.xyxy[0][0]) *
                      (x.xyxy[0][3] - x.xyxy[0][1])
    )

    x1, y1, x2, y2 = best_box.xyxy[0].cpu().numpy().astype(int)

    return img[y1:y2, x1:x2]