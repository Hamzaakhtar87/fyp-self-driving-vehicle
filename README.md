# FYP: Resource-Constrained Self-Driving Vehicle

A prototype implementation of a self-driving vehicle system designed for resource-constrained environments.

## Project Overview

This project implements a self-driving vehicle system using:
- **Line Following**: Computer vision-based lane detection and following
- **Object Detection**: YOLOv5-based object detection for obstacle avoidance
- **Resource Optimization**: Designed to run on resource-constrained hardware

## Features

- Real-time line detection and following
- YOLOv5s-based object detection
- Optimized for embedded systems and low-power devices
- Python-based implementation for easy deployment

## Project Structure

```
.
├── Code/
│   ├── line_and_objectDetection.py  # Combined line following and object detection
│   ├── line_follwoing.py            # Standalone line following module
│   ├── reset.py                     # System reset utility
│   ├── yolov5s.pt                   # YOLOv5 small model weights
│   └── yolov5s/                     # YOLOv5 implementation
├── BSAI-7/                          # Additional project files
└── A Prototype for Resource-_Constrained Self-Driving Vehicle.pdf  # Research paper
```

## Requirements

- Python 3.x
- OpenCV
- PyTorch
- YOLOv5 dependencies

## Usage

### Line Following Only
```bash
python Code/line_follwoing.py
```

### Line Following with Object Detection
```bash
python Code/line_and_objectDetection.py
```

### Reset System
```bash
python Code/reset.py
```

## Documentation

For detailed information about the project methodology, implementation, and results, please refer to the research paper: `A Prototype for Resource-_Constrained Self-Driving Vehicle.pdf`

## License

This is an academic project developed as a Final Year Project (FYP).

## Authors

Developed as part of the BSAI program.
