#include <SoftwareSerial.h>
#include <Servo.h>

// === Communication ===
SoftwareSerial mySerial(10, 11);  // Bluetooth module RX/TX
char command;

// === Motor Control ===
int in1 = 5;
int in2 = 4;
int ena = 6;
int Speed = 255;

// === Servo (Steering) ===
int servoPin = 9;
Servo steeringServo;

// === Ultrasonic Sensors ===
const int trigPins[] = {A1, A2, A4, 7};  // Trigger pins: Right, Front, Left, Back
const int echoPins[] = {A0, A3, A5, 8};  // Echo pins
const char* sensorNames[] = {"Right", "Front", "Left", "Back"};
int sensorDistances[4];
const int obstacleThreshold = 15;  // cm

void setup() {
  Serial.begin(9600);
  mySerial.begin(9600);

  pinMode(in1, OUTPUT); pinMode(in2, OUTPUT); pinMode(ena, OUTPUT);
  steeringServo.attach(servoPin);
  steeringServo.write(105);  // Default: center

  for (int i = 0; i < 4; i++) {
    pinMode(trigPins[i], OUTPUT);
    pinMode(echoPins[i], INPUT);
  }

  Serial.println("Smart Self-Driving Car Initialized");
}

void loop() {
  readAllUltrasonicSensors();
  checkCommandInput();

  // Stop if obstacle is in front
  if (sensorDistances[1] < obstacleThreshold && sensorDistances[1] > 0) {
    Stop();
    Serial.println("Obstacle Ahead - Stopping");
    return;
  }

  MoveForward();
}

// Read incoming angle or stop command
void checkCommandInput() {
  if (Serial.available()) {
    String input = Serial.readStringUntil('\n');
    input.trim();

    if (input == "S") {
      Stop();
    } else {
      int angle = input.toInt();
      if (angle >= 30 && angle <= 150) {
        steeringServo.write(angle);
        Serial.print("Steering Angle Set To: ");
        Serial.println(angle);
      }
    }
  }
}

// Forward movement
void MoveForward() {
  analogWrite(ena, Speed);
  digitalWrite(in1, HIGH);
  digitalWrite(in2, LOW);
}

// Stop movement
void Stop() {
  analogWrite(ena, 0);
  digitalWrite(in1, LOW);
  digitalWrite(in2, LOW);
}

// Read all ultrasonic distances
void readAllUltrasonicSensors() {
  for (int i = 0; i < 4; i++) {
    long duration, distance;
    digitalWrite(trigPins[i], LOW);
    delayMicroseconds(2);
    digitalWrite(trigPins[i], HIGH);
    delayMicroseconds(10);
    digitalWrite(trigPins[i], LOW);

    duration = pulseIn(echoPins[i], HIGH, 30000);
    distance = duration * 0.034 / 2;
    sensorDistances[i] = duration == 0 ? 999 : distance;

    Serial.print(sensorNames[i]); Serial.print(": ");
    Serial.print(sensorDistances[i]); Serial.println(" cm");
  }
  Serial.println("----------------------------");
}
