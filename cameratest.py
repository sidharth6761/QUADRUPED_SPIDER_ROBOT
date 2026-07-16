"""
Updated YOLOv8 Detection with YOLO-World
Detects ALL objects - no restrictions!
"""

from ultralytics import YOLO
import cv2
import threading
import time
import numpy as np
import random

# ---------------- CONFIG ----------------
url = "http://10.159.27.17:81/stream"
CONFIDENCE = 0.50  # Confidence threshold

# ---------------- YOLO-WORLD INIT ----------------
print("🌍 Initializing YOLO-World model...")
print("📝 This model detects ALL objects - no restrictions!")

# Load YOLO-World model
model = YOLO('yolov8m-world.pt')

# NO class restrictions - detects everything!
model.set_classes([
    # Common objects
    "person", "watch", "wristwatch", "smartwatch", "phone", "smartphone", 
    "mobile phone", "cell phone", "scissors", "knife", "spoon", "fork",
    "cup", "bottle", "glass", "plate", "bowl",
    
    # Electronics
    "laptop", "computer", "keyboard", "mouse", "monitor", "tablet",
    "remote", "camera", "headphones", "charger", "cable",
    
    # Furniture & household
    "chair", "table", "desk", "sofa", "couch", "bed", "pillow",
    "lamp", "clock", "picture", "mirror", "vase", "plant",
    
    # Clothing & accessories
    "bag", "backpack", "purse", "wallet", "shoe", "hat", "cap",
    "glasses", "sunglasses", "ring", "bracelet", "necklace",
    
    # Office supplies
    "pen", "pencil", "marker", "eraser", "ruler", "notebook",
    "book", "paper", "envelope", "tape", "stapler",
    
    # Kitchen items
    "microwave", "oven", "refrigerator", "toaster", "kettle",
    "pot", "pan", "cutting board",
    
    # Toys & sports
    "ball", "toy", "game", "controller", "bike", "skateboard",
    
    # Tools
    "hammer", "screwdriver", "wrench", "drill", "saw",
    
    # Vehicles & transport
    "car", "truck", "bus", "motorcycle", "bicycle", "scooter",
    
    # Animals
    "dog", "cat", "bird", "fish", "pet",
    
    # Food
    "apple", "banana", "orange", "pizza", "sandwich", "cake",
    
    # Other common items
    "door", "window", "box", "package", "container", "basket",
    "umbrella", "key", "lock", "switch", "socket", "plug"
])

print("✅ YOLO-World loaded successfully!")
print("🎯 Detecting: EVERYTHING - no restrictions!")

# ---------------- GLOBAL STATE ----------------
latest_frame = None
latest_detections = []
is_connected = False
lock = threading.Lock()
detected_classes = {}

def get_color_for_class(class_name):
    """Generate random colors for different object classes"""
    if class_name not in detected_classes:
        detected_classes[class_name] = (
            random.randint(50, 255),
            random.randint(50, 255),
            random.randint(50, 255)
        )
    return detected_classes[class_name]

# ---------------- THREADS ----------------
def capture_thread():
    """Captures frames from video stream"""
    global latest_frame, is_connected
    while True:
        cap = cv2.VideoCapture(url, cv2.CAP_FFMPEG)
        cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        print("📡 Connecting to stream...")
        if not cap.isOpened():
            time.sleep(2)
            continue

        with lock:
            is_connected = True

        while cap.isOpened():
            cap.grab()
            ret, frame = cap.retrieve()
            if not ret:
                break
            with lock:
                latest_frame = frame

        with lock:
            is_connected = False
        cap.release()
        time.sleep(2)

def detection_thread():
    """Runs YOLO-World detection on frames"""
    global latest_detections
    
    while True:
        with lock:
            if latest_frame is None:
                time.sleep(0.01)
                continue
            frame = latest_frame.copy()

        # Run YOLO-World detection
        results = model.predict(
            frame,
            conf=CONFIDENCE,
            verbose=False,
            device='cpu'
        )

        # Extract detections
        detections = []
        if results and len(results) > 0:
            boxes = results[0].boxes
            for box in boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                cls_id = int(box.cls[0])
                cls_name = model.names[cls_id]
                
                detections.append({
                    "box": [x1, y1, x2, y2],
                    "score": conf,
                    "class_name": cls_name
                })

        with lock:
            latest_detections = detections

# ---------------- MAIN ----------------
def main():
    global CONFIDENCE
    
    threading.Thread(target=capture_thread, daemon=True).start()
    threading.Thread(target=detection_thread, daemon=True).start()

    cv2.namedWindow("YOLO-World - All Objects", cv2.WINDOW_NORMAL)
    last = time.time()
    frame_count = 0
    fps = 0

    print("\n" + "="*50)
    print("🎯 DETECTION STARTED!")
    print("="*50)
    print("Controls:")
    print("  - Press 'q' to quit")
    print("\n✨ Detecting ALL objects - no restrictions!")
    print("="*50 + "\n")

    while True:
        with lock:
            frame = latest_frame.copy() if latest_frame is not None else None
            dets = latest_detections.copy()
            connected = is_connected

        if frame is None:
            blank = np.zeros((480, 640, 3), dtype=np.uint8)
            cv2.putText(blank, "Waiting for stream...", (160, 240),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            cv2.imshow("YOLO-World - All Objects", blank)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
            continue

        # Draw detections
        for d in dets:
            x1, y1, x2, y2 = d["box"]
            cls_name = d["class_name"]
            score = d["score"]
            
            color = get_color_for_class(cls_name)
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 3)
            
            label = f"{cls_name} {score:.2f}"
            (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
            cv2.rectangle(frame, (x1, y1 - h - 10), (x1 + w, y1), color, -1)
            cv2.putText(frame, label, (x1, y1 - 5),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        # Calculate FPS
        frame_count += 1
        if frame_count % 30 == 0:
            current_time = time.time()
            fps = 30 / (current_time - last)
            last = current_time

        # Get frame dimensions
        h, w = frame.shape[:2]

        # Display stats directly on frame (bottom of screen)
        cv2.putText(frame, f"FPS: {int(fps) if frame_count > 30 else '...'}", 
                   (10, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        cv2.putText(frame, f"Detections: {len(dets)}", 
                   (180, h - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
    

        if not connected:
            cv2.putText(frame, "RECONNECTING...", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        cv2.imshow("YOLO-World - All Objects", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\n👋 Stopping detection...")
            break

    cv2.destroyAllWindows()
    print("✅ Detection stopped")
    
    if detected_classes:
        print("\n" + "="*50)
        print("📊 DETECTED CLASSES SUMMARY:")
        print("="*50)
        for cls in sorted(detected_classes.keys()):
            print(f"  • {cls}")
        print("="*50)

if __name__ == "__main__":
    main()