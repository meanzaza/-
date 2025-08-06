import cv2
import zmq
import time
import torch
from ultralytics import YOLO

# ─────────── Load YOLO Model ───────────
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
model = YOLO(r"C:\Users\panis\runs\detect\train3\weights\best.pt")
model.to(device)
model.eval()

# ─────────── ZMQ REP Socket ───────────
context = zmq.Context()
socket = context.socket(zmq.REP)
socket.bind("tcp://*:5555")

# ─────────── Camera ───────────
cap = cv2.VideoCapture(1)

class_mapping = {
    "red": "red",
    "green": "green",
    "blue": "blue"
}

while True:
    try:
        message = socket.recv_string()
        if message != "detect":
            socket.send_string("none")
            continue

        ret, frame = cap.read()
        if not ret:
            socket.send_string("none")
            continue

        frame_resized = cv2.resize(frame, (640, 640))
        results = model(frame_resized, conf=0.8)[0]

        detected_color = "none"

        for box in results.boxes:
            cls_id = int(box.cls.item())
            class_name = model.names[cls_id]
            if class_name in class_mapping:
                detected_color = class_mapping[class_name]
                break  # Only one detection needed

        socket.send_string(detected_color)
        print(f"📦 Sent detection: {detected_color}")

        # Optional: show image
        cv2.imshow("Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    except zmq.ZMQError as e:
        print("❌ ZMQ Error:", e)
        break

cap.release()
cv2.destroyAllWindows()
