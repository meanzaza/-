import cv2
from ultralytics import YOLO

# === Load your trained YOLOv12 model ===
model = YOLO(r"C:\Users\panis\runs\detect\train\weights\best.pt")  # Update path if different

###### === Open webcam ===
cap = cv2.VideoCapture(1)  # 0 is the default webcam

if not cap.isOpened():
    print("Error: Cannot access webcam")
    exit()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # === Resize frame (optional) ===
    resized_frame = cv2.resize(frame, (640, 640))  # Resize to model input size

    # === Run YOLOv8 prediction ===
    results = model.predict(resized_frame, conf=0.25, verbose=False)

    # === Draw results ===
    annotated_frame = results[0].plot()  # Auto-draw bounding boxes

    # === Show the annotated frame ===
    cv2.imshow('YOLOv12 Real-Time Detection', annotated_frame)

    # === Press 'q' to quit ===
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# === Clean up ===
cap.release()
cv2.destroyAllWindows()
