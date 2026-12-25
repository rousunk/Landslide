// Improved Arduino ultrasonic landslide alert
const int trigPin = 9;
const int echoPin = 10;
const int ledPin = 13;
const long thresholdCm = 23;
void setup() {
  Serial.begin(9600);
  pinMode(ledPin, OUTPUT);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
}
void loop() {
  digitalWrite(trigPin, LOW);
  delayMicroseconds(2);
  digitalWrite(trigPin, HIGH);
  delayMicroseconds(10);
  digitalWrite(trigPin, LOW);
  long duration = pulseIn(echoPin, HIGH, 30000);
  if (duration == 0) { Serial.println("No echo"); delay(60); return; }
  long distance = (duration / 2) / 29.1;
  Serial.print(distance); Serial.println(" CM");
  digitalWrite(ledPin, distance <= thresholdCm ? HIGH : LOW);
  delay(60);
}
