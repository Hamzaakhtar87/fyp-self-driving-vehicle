import serial
import time

# Setup the serial connection (change COM port and baud rate as per your system)
arduino = serial.Serial('/dev/ttyUSB0', 9600)  # Replace COM3 with your correct port
time.sleep(2)  # Wait for the Arduino to initialize

def send_command(command):
    print(f"Sending command: {command}")
    arduino.write(command.encode())  # Send the command to Arduino

def control_robot():
    while True:
        # Get user input for the control commands
        command = input("Enter command (F: forward, B: backward, S: stop, L: left, R: right, X: center steering, 0-9 for speed): ")
        
        if command in ['F', 'B', 'S', 'L', 'R', 'X', '0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'q']:
            send_command(command)
        else:
            print("Invalid command! Please enter a valid command.")

# Start controlling the robot
control_robot()

