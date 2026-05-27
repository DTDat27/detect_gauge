import cv2
import numpy as np
import streamlit as st

# def detect_needle(gauge):

#     gray = cv2.cvtColor(gauge, cv2.COLOR_BGR2GRAY)

#     # --- STEP 1: tăng contrast ---
#     gray = cv2.equalizeHist(gray)

#     # --- STEP 2: threshold (tách kim) ---
#     _, mask = cv2.threshold(gray, 70, 255, cv2.THRESH_BINARY_INV)

#     # --- STEP 3: morphology ---
#     kernel = np.ones((3,3), np.uint8)
#     mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=2)

#     # --- STEP 4: tìm contour ---
#     contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#     h, w = gauge.shape[:2]
#     center = (w//2, h//2)

#     best_cnt = None
#     max_len = 0

#     for cnt in contours:
#         x, y, wc, hc = cv2.boundingRect(cnt)
#         length = max(wc, hc)

#         # lọc kim (dài + mảnh)
#         if length > max_len and length > 0.3 * min(w, h):
#             max_len = length
#             best_cnt = cnt

#     if best_cnt is None:
#         return None, center

#     # --- STEP 5: fit line ---
#     [vx, vy, x0, y0] = cv2.fitLine(best_cnt, cv2.DIST_L2, 0, 0.01, 0.01)

#     x1 = int(x0 - vx * 1000)
#     y1 = int(y0 - vy * 1000)
#     x2 = int(x0 + vx * 1000)
#     y2 = int(y0 + vy * 1000)



#     st.image(mask, caption="Mask", channels="GRAY")
#     return (x1, y1, x2, y2), center



def detect_needle(gauge):
    gray = cv2.cvtColor(gauge, cv2.COLOR_BGR2GRAY)

    # --- STEP 1: tạo mask hình tròn ---
    h, w = gray.shape
    center = (w//2, h//2)
    radius = int(min(w, h) * 0.45)

    mask = np.zeros_like(gray)
    cv2.circle(mask, center, radius, 255, -1)

    # --- STEP 2: edge ---
    edges = cv2.Canny(gray, 50, 150)
    edges = cv2.bitwise_and(edges, edges, mask=mask)

    # --- STEP 3: Hough ---
    lines = cv2.HoughLinesP(edges, 1, np.pi/180,
                            threshold=60,
                            minLineLength=80,
                            maxLineGap=15)

    if lines is None:
        return None, center

    # --- STEP 4: chọn line tốt nhất ---
    best_line = None
    best_score = 0

    for line in lines:
        x1,y1,x2,y2 = line[0]

        length = np.hypot(x2-x1, y2-y1)

        # ưu tiên line đi qua gần tâm
        d1 = np.hypot(x1-center[0], y1-center[1])
        d2 = np.hypot(x2-center[0], y2-center[1])

        if min(d1, d2) < 40:  # gần tâm
            if length > best_score:
                best_score = length
                best_line = (x1,y1,x2,y2)

    return best_line, center