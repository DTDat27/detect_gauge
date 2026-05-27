# import numpy as np

# def angle_to_value(angle, min_angle, max_angle, min_val, max_val):

#     # xử lý wrap 360
#     if max_angle < min_angle:
#         max_angle += 360

#     if angle < min_angle:
#         angle += 360

#     # normalize
#     ratio = (angle - min_angle) / (max_angle - min_angle)

#     # CLAMP (QUAN TRỌNG)
#     ratio = max(0, min(1, ratio))

#     value = ratio * (max_val - min_val) + min_val

#     return value

import numpy as np

def angle_to_value(angle, min_angle, max_angle, min_val, max_val):

    # --- STEP 1: chuẩn hóa về [0, 360)
    angle = angle % 360
    min_angle = min_angle % 360
    max_angle = max_angle % 360

    # --- STEP 2: xử lý wrap-around
    if max_angle < min_angle:
        max_angle += 360

    if angle < min_angle:
        angle += 360

    # --- STEP 3: tránh chia cho 0
    if abs(max_angle - min_angle) < 1e-6:
        print("❌ Lỗi calibration: min_angle == max_angle")
        return min_val

    # --- STEP 4: normalize
    ratio = (angle - min_angle) / (max_angle - min_angle)

    # --- STEP 5: clamp
    ratio = max(0.0, min(1.0, ratio))

    # --- STEP 6: map sang giá trị thực
    value = ratio * (max_val - min_val) + min_val

    return value