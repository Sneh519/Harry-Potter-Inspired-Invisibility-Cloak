import cv2
import numpy as np
import time

camera = cv2.VideoCapture(0)
time.sleep(2)

bg_frame = None
last_bg_capture = 0
bg_interval = 10

kernel = np.ones((3, 3), np.uint8)
 
while camera.isOpened():
    grabbed, frame = camera.read()
    if not grabbed:
        break

    frame = np.flip(frame, 1)

    if bg_frame is None or time.time() - last_bg_capture > bg_interval:
        bg_frame = frame.copy()
        last_bg_capture = time.time()

    hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    lower1 = np.array([0, 120, 70])
    upper1 = np.array([10, 255, 255])
    lower2 = np.array([170, 120, 70])
    upper2 = np.array([179, 255, 255])

    mask_a = cv2.inRange(hsv_frame, lower1, upper1)
    mask_b = cv2.inRange(hsv_frame, lower2, upper2)
    red_mask = mask_a + mask_b

    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, kernel)
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_DILATE, kernel)

    mask_inv = cv2.bitwise_not(red_mask)

    cloak_part = cv2.bitwise_and(bg_frame, bg_frame, mask=red_mask)
    visible_part = cv2.bitwise_and(frame, frame, mask=mask_inv)

    output = cv2.addWeighted(cloak_part, 1, visible_part, 1, 0)

    cv2.imshow("Invisibility Cloak", output)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()