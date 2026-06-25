# Smart Driver Guardian 🚗

An AI and IoT-based driver monitoring system developed as a university project.

## 📌 Overview

Smart Driver Guardian uses a webcam to analyze the driver's facial emotions in real time. Based on the detected emotional state, the system calculates a risk score and sends the result to an Arduino Uno through serial communication.

The Arduino provides visual feedback using LEDs to indicate the driver's current risk level.

---

## ✨ Features

- Real-time webcam monitoring
- Facial emotion recognition using DeepFace
- Risk score calculation
- Stable risk estimation using recent frames
- Serial communication with Arduino Uno
- LED-based warning system

---

## 🛠 Technologies

- Python
- OpenCV
- DeepFace
- TensorFlow
- PySerial
- Arduino Uno

---

## 📂 Project Structure

```
smart_driver_guardian/
│
├── main.py
├── config/
├── vision/
├── risk/
├── communication/
├── arduino/
├── docs/
└── requirements.txt
```

---

## 🚦 Risk Levels

| Risk | LED |
|------|-----|
| 0–25% | 🟢 Green |
| 25–50% | 🔵 Blue |
| >50% | 🔴 Red |

---

## 🚀 Installation

```bash
pip install -r requirements.txt
```

Run:

```bash
python main.py
```

---

## 🔧 Hardware

- Arduino Uno
- USB Webcam
- Breadboard
- 3 LEDs
- 3 × 220Ω Resistors
- Jumper Wires

---

## 📈 Future Improvements

- Driver drowsiness detection
- Eye blink analysis
- Head pose estimation
- ESP32 integration
- Mobile notifications
- Web dashboard

---

## 👨‍💻 Author

Parsa Esmaili

University Project — AI + IoT