import cv2
import torch
import serial
import time
import numpy as np
import warnings

# === Suppress future warnings (PyTorch AMP) ===
warnings.filterwarnings("ignore", category=UserWarning)

# === Load YOLOv5 model ===
model = torch.hub.load('ultralytics/yolov5', 'yolov5s')
model.conf = 0.5

# === Serial connection to Arduino ===
ser = serial.Serial('/dev/ttyUSB0', 9600, timeout=1)  # Change if needed
time.sleep(2)

# === Lane detection with dual-line filtering ===
def detect_steering_angle(frame):
    height, width = frame.shape[:2]
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edges = cv2.Canny(blur, 50, 150)

    # Mask ROI (triangular lower half)
    mask = np.zeros_like(edges)
    roi = np.array([[0, height], [width//2, height//2], [width, height]])
    cv2.fillPoly(mask, [roi], 255)
    masked = cv2.bitwise_and(edges, mask)

    lines = cv2.HoughLinesP(masked, 1, np.pi/180, 50, maxLineGap=50)
    if lines is None:
        return 105

    left_lines, right_lines = [], []

    for line in lines:
        x1, y1, x2, y2 = line[0]
        if x2 == x1:
            continue  # avoid vertical lines
        slope = (y2 - y1) / (x2 - x1)
        if abs(slope) < 0.3 or abs(slope) > 5:
            continue  # filter flat/noisy lines

        if slope < 0:
            left_lines.append((x1, y1, x2, y2))
        else:
            right_lines.append((x1, y1, x2, y2))

        # Draw lines (all candidates)
        cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

    if not left_lines or not right_lines:
        return 105

    def avg_x(lines):
        return int(np.mean([x1 + x2 for x1, _, x2, _ in lines]) / 2)

    left_x = avg_x(left_lines)
    right_x = avg_x(right_lines)
    lane_center = (left_x + right_x) // 2
    frame_center = width // 2
    deviation = (lane_center - frame_center) / (width / 2)

    angle = 105 - (deviation * 40)
    angle = int(np.clip(angle, 30, 150))

    # Draw lane center
    cv2.line(frame, (lane_center, height), (frame_center, height), (255, 0, 0), 2)
    return angle

# === Detect objects using YOLOv5 ===
def detect_object_and_decide(frame):
    results = model(frame)
    df = results.pandas().xyxy[0]

    if not df.empty and ('person' in df['name'].values or 'stop sign' in df['name'].values):
        return 'S', results
    return None, results

# === Start capturing video ===
cap = cv2.VideoCapture(2)
print("Smart Self-Driving Car Vision System Started")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    resized = cv2.resize(frame, (640, 480))
    object_cmd, results = detect_object_and_decide(resized)
    steering_angle = detect_steering_angle(resized)

    results.render()  # Draw bounding boxes

    if object_cmd:
        ser.write(object_cmd.encode())
        print(f"[STOP] Sent command: {object_cmd}")
    else:
        ser.write(f"{steering_angle}\n".encode())
        print(f"[MOVE] Sent angle: {steering_angle}")

    # Show vision window
    cv2.imshow("Smart Car Vision", results.ims[0])  # use .ims[0] for new YOLOv5

    # ESC key to quit
    key = cv2.waitKey(1)
    if key == 27:
        print("ESC pressed. Exiting...")
        break

# === Cleanup ===
ser.close()
cap.release()
cv2.destroyAllWindows()

