#include <Servo.h>
// #include <time.h>
Servo servo;

void setup() {
  servo.attach(9); // Attach servo to pin 12 on ESP32
  Serial.begin(9600); // Initialize serial communication
}

void loop() {
  if (Serial.available() > 0) {
    int angle = Serial.parseInt(); // Read angle from serial
    servo.write(angle); // Set servo position
    // delay(0.1);
    // servo.write(0);
  }
}
