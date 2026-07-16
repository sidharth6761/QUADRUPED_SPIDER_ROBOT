# 🕷️ S.P.I.D.E.R. - AI Powered Quadruped Robot

An ESP32-based 12-DOF quadruped spider robot with WiFi control, smooth servo gait generation, and real-time AI object detection using YOLO-World.

The robot combines embedded systems, robotics, computer vision, and wireless communication to create an intelligent mobile platform capable of autonomous perception and controlled movement.
<img width="1600" height="900" alt="WhatsApp Image 2025-11-26 at 00 02 25_af3d37b6" src="https://github.com/user-attachments/assets/f3ba2808-dd5e-4cfa-b747-aa1a6f0f9bed" />

---

# 🚀 Features

## 🤖 Robot Platform

- 12-DOF quadruped walking mechanism
- ESP32-based control system
- PCA9685 16-channel PWM servo driver
- 12 servo motor control
- Smooth servo interpolation for natural motion
- Multiple walking gaits:
  - Forward movement
  - Backward movement
  - Left turning
  - Right turning
  - Idle/home position
  - Emote animations

---

## 🌐 Wireless Control

The robot is controlled through a WiFi-based web interface hosted directly on the ESP32.

Features:

- Mobile-friendly control dashboard
- Keyboard control support
- Real-time command execution
- No external controller required

Controls:

| Key | Action |
|---|---|
| W / ↑ | Move Forward |
| S / ↓ | Move Backward |
| A / ← | Turn Left |
| D / → | Turn Right |
| H | Initialize Position |
| ✨ | Robot Emote |

---

# 🧠 AI Vision System

The robot uses a separate Python-based computer vision system powered by YOLO-World.

## Vision Features

- Real-time object detection
- Open-vocabulary detection
- Live camera stream processing
- Bounding box visualization
- Object confidence scoring
- FPS monitoring

Supported detection examples:

- People
- Electronics
- Furniture
- Tools
- Vehicles
- Animals
- Food items
- Household objects

---

# 🏗️ System Architecture

```
                 ESP32-CAM
                     |
                     |
              WiFi Video Stream
                     |
                     |
              Python AI System
                     |
              YOLO-World Model
                     |
          Object Detection Pipeline
                     |
          Decision / Control Logic
                     |
              ESP32 Robot Controller
                     |
              PCA9685 PWM Driver
                     |
             12 Servo Motors
                     |
              Quadruped Movement
```

---

# 🛠️ Hardware Components

| Component | Description |
|---|---|
| ESP32 | Main robot controller |
| PCA9685 | 16-channel PWM servo driver |
| Servo Motors | 12 × positional servo motors |
| ESP32-CAM / IP Camera | Vision input |
| Battery Pack | Portable power source |
| Quadruped Frame | Mechanical structure |

---

# 💻 Software Stack

## Embedded Firmware

- Arduino IDE
- C++
- ESP32 WiFi Library
- WebServer Library
- Adafruit PWM Servo Driver Library

## AI Vision

- Python
- OpenCV
- Ultralytics YOLO-World
- NumPy
- Thread-based video processing

---

# ⚙️ Robot Control Flow

```
User Input
    |
    |
ESP32 Web Server
    |
    |
Movement Command
    |
    |
Gait Generator
    |
    |
Servo Position Control
    |
    |
Robot Motion
```

---

# 🦿 Servo Motion System

The robot uses smooth interpolation instead of instant servo jumps.

Features:

- Target angle tracking
- Gradual position updates
- Reduced mechanical stress
- Natural walking motion

Example:

```
Current Position
        |
        |
        ↓
Smooth Angle Transition
        |
        |
        ↓
Target Position
```

---

# 🧠 YOLO-World Detection Pipeline

```
Camera Stream
      |
      |
OpenCV Capture Thread
      |
      |
YOLO-World Inference
      |
      |
Object Classification
      |
      |
Bounding Box Display
      |
      |
Robot Decision Layer
```


# 🔧 Setup Instructions

## ESP32 Setup

1. Install Arduino IDE
2. Install ESP32 board package
3. Install libraries:

```
Adafruit PWM Servo Driver
WiFi
WebServer
Wire
```

4. Update WiFi credentials:

```cpp
const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASSWORD";
```

5. Upload code to ESP32.

---

## AI Vision Setup

Install dependencies:

```bash
pip install ultralytics opencv-python numpy
```

Download YOLO-World model:

```python
model = YOLO("yolov8m-world.pt")
```

Run:

```bash
python yolo_detection.py
```

---

# 🎯 Future Improvements

- Autonomous navigation
- Obstacle avoidance
- Object tracking
- Person following mode
- Inverse kinematics based walking
- ROS2 integration
- SLAM mapping
- Voice control
- Robotic arm attachment
- Edge AI deployment

---

# 📸 Project Highlights

- Designed and built a complete quadruped robotic platform
- Implemented custom walking gaits
- Developed wireless robot control interface
- Integrated AI-based object detection
- Combined embedded systems with computer vision

---

# 👨‍💻 Author

**Shantinikethan Sidharth**

Embedded Systems | Robotics | Computer Vision
