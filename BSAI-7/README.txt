Project Title: A Prototype for Resource-Constrained Self-Driving Vehicle
Team Members:
- Hilal Khan (AWKUM-21116407)
- Waqas Ahmad (AWKUM-2115503269)
- Muhammad Hamza (AWKUM-21120407)

Supervisor: Dr. Aamir Akbar

==============================================
Directory Structure
----------------------------------------------
BSAI-7/
│
├── README.txt             # Instructions for running the code
└── src/                   # Contains all source code
    ├── arduino_nano_code.ino        # Arduino Nano sketch (motor control, ultrasonic, servo)
    ├── smart_car_vision.py          # Python script for YOLOv5 + lane detection
    └── requirements.txt             # Python libraries required for smart_car_vision.py

==============================================
Instructions for Running the Project
----------------------------------------------

🔧 Hardware Components:
- Arduino Nano
- USB Webcam
- 4-Channel Relay Module
- Servo Motor
- HC-SR04 Ultrasonic Sensors (x4)
- DC Motors + Wheels
- Power Supply (Battery)
- USB Cable (for laptop-to-Arduino connection)

----------------------------------------------
🖥️ Software Setup (Python Script on Laptop)
----------------------------------------------
1. Install Python 3.8 or later (recommended: Anaconda or system Python)
2. Make sure `pip` is available.
3. Run the following command in terminal to install required libraries:

   pip install -r requirements.txt

4. Connect Arduino Nano to the laptop via USB.
5. Ensure the port in the code is correct (`/dev/ttyUSB0` for Linux, `COMx` for Windows).
6. Run the script:

   python smart_car_vision.py

----------------------------------------------
🔌 Upload Arduino Code
----------------------------------------------
1. Open `arduino_nano_code.ino` in Arduino IDE.
2. Select correct board: Tools → Board → Arduino Nano.
3. Select correct port: Tools → Port → (your Nano’s port).
4. Click Upload.

Arduino will:
- Receive steering angle values (30–150) via serial.
- Stop if a stop signal `'S'` is received.
- Override with ultrasonic sensor readings if obstacles are nearby.

----------------------------------------------
🚀 Expected Behavior
----------------------------------------------
- Car follows lane using vision-based steering.
- Detects objects (YOLOv5: person, stop sign) and stops.
- Avoids collisions via ultrasonic sensors.
- Smooth turns using servo motor (angle-based control).




