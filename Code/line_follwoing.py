import cv2
import numpy as np
import serial
import time

# Set up serial communication with Arduino
ser = serial.Serial('/dev/ttyUSB0', 9600)  # Change to your actual COM port
time.sleep(2)

def send_command(cmd):
    ser.write(cmd.encode())
    print(f"Sent: {cmd}")

def region_of_interest(img, vertices):
    mask = np.zeros_like(img)
    cv2.fillPoly(mask, [vertices], 255)
    masked = cv2.bitwise_and(img, mask)
    return masked

def get_lane_lines(frame):
    height, width = frame.shape[:2]

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Gaussian Blur
    blur = cv2.GaussianBlur(gray, (3, 3), 0)

    # Canny Edge Detection
    edges = cv2.Canny(blur, 30, 100)

    # Define region of interest
    roi_vertices = np.array([
        [(0, height), (width * 0.2, height * 0.6), (width * 0.8, height * 0.6), (width, height)]
    ], dtype=np.int32)
    cropped_edges = region_of_interest(edges, roi_vertices[0])

    # Hough Line Transform
    lines = cv2.HoughLinesP(cropped_edges, 1, np.pi/180, threshold=30, minLineLength=20, maxLineGap=100)

    return lines, cropped_edges

def decide_direction(lines, frame_width):
    left_x = []
    right_x = []

    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]

            if x2 - x1 == 0:
                continue  # Avoid division by zero

            slope = (y2 - y1) / (x2 - x1)

            if abs(slope) < 0.3:
                continue  # Too horizontal

            if slope < 0:
                left_x.append(x1)
                left_x.append(x2)
            else:
                right_x.append(x1)
                right_x.append(x2)

    if left_x and right_x:
        left_mean = np.mean(left_x)
        right_mean = np.mean(right_x)
        lane_center = (left_mean + right_mean) / 2
        frame_center = frame_width / 2
        offset = lane_center - frame_center

        # Decide direction based on offset
        if abs(offset) < 20:
            return 'F'  # Forward
        elif offset < 0:
            return 'L'  # Slight Left
        else:
            return 'R'  # Slight Right
    elif left_x:
        return 'L'
    elif right_x:
        return 'R'
    else:
        return 'S'  # Stop - no lines

# Capture from camera
cap = cv2.VideoCapture(2)  # Or change index

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (640, 480))
    lines, edge_debug = get_lane_lines(frame)
    direction = decide_direction(lines, frame.shape[1])
    send_command(direction)

    # Draw detected lines
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(frame, (x1, y1), (x2, y2), (0, 255, 0), 4)

    # Debug info
    cv2.putText(frame, f'Direction: {direction}', (20, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
    cv2.putText(frame, f'Lines Detected: {len(lines) if lines is not None else 0}', (20, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

    # Display frame
    cv2.imshow("Lane Detection", frame)
    cv2.imshow("Edges", edge_debug)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        send_command('S')
        break

cap.release()
cv2.destroyAllWindows()
ser.close()

