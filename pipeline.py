from src.detect_gauge import detect_gauge
from src.detect_needle import detect_needle
from src.value_reader import angle_to_value
from src.calibration import auto_calibrate
import numpy as np
import cv2

def get_tip(line, center):
    x1,y1,x2,y2 = line

    d1 = np.hypot(x1-center[0], y1-center[1])
    d2 = np.hypot(x2-center[0], y2-center[1])

    return (x1,y1) if d1 > d2 else (x2,y2)

def run_pipeline(img_path):
    gauge = detect_gauge(img_path)

    line, center = detect_needle(gauge)

    if line is None:
        print("❌ Không detect được kim")
        return gauge, None

    # ✅ FIX 2: lấy tip đúng
    tip = get_tip(line, center)

    # ✅ FIX 3: tính angle chuẩn
    dx = tip[0] - center[0]
    dy = center[1] - tip[1]

    angle = np.degrees(np.arctan2(dy, dx))
    if angle < 0:
        angle += 360

    # calibration (tạm fix cứng)
    min_angle = 210
    max_angle = 330

    value = angle_to_value(angle, min_angle, max_angle, 0, 10)

    print("Line:", line)
    print("Tip:", tip)
    print("Angle:", angle)
    print("Value:", value)

    return gauge, value