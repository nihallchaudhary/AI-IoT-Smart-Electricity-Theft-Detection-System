// ELECTRICITY THEFT DETECTION SYSTEM
// ESP32 Sensor Reading Code

// Sensors:
// ZMPT101B -> AC Voltage Sensor
// SCT013   -> Main Line Current Sensor
// ACS712   -> Branch Current Sensors

#define ZMPT_PIN 33
#define SCT_PIN 34
#define ACS1_PIN 35
#define ACS2_PIN 32

const float VREF = 3.3;
const int ADC_COUNTS = 4095;

float ACS_SENSITIVITY = 0.185;
float SCT_CALIBRATION = 33.0;
float ZMPT_CALIBRATION = 815.0;

void setup() {
  Serial.begin(115200);
  analogSetAttenuation(ADC_11db);
  delay(2000);
}

float readRMS(int pin) {

  long sum = 0;
  double sumSq = 0;
  int samples = 4000;

  // Calculate ADC offset
  for (int i = 0; i < samples; i++) {
    sum += analogRead(pin);
    delayMicroseconds(50);
  }

  float offset = (float)sum / samples;

  // RMS calculation
  for (int i = 0; i < samples; i++) {
    float value = analogRead(pin) - offset;
    sumSq += value * value;
    delayMicroseconds(50);
  }

  return sqrt(sumSq / samples);
}

float readACS(int pin) {

  float rms = readRMS(pin);

  float voltage = (rms * VREF) / ADC_COUNTS;
  float current = voltage / ACS_SENSITIVITY;

  if (current < 0.05)
    current = 0;

  return current;
}

float readSCT(int pin) {

  float rms = readRMS(pin);

  float voltage = (rms * VREF) / ADC_COUNTS;
  float current = voltage * SCT_CALIBRATION;

  if (current < 0.05)
    current = 0;

  return current;
}

float readVoltage(int pin) {

  float rms = readRMS(pin);

  float voltage = (rms * VREF) / ADC_COUNTS;
  float mainsVoltage = voltage * ZMPT_CALIBRATION;

  if (mainsVoltage < 20)
    mainsVoltage = 0;

  return mainsVoltage;
}

void loop() {

  float lineVoltage = readVoltage(ZMPT_PIN);

  float lineCurrent = readSCT(SCT_PIN);

  float singleBulbCurrent = readACS(ACS1_PIN);

  float seriesBulbCurrent = readACS(ACS2_PIN);

  // Force current to zero if voltage is absent
  if (lineVoltage < 20) {
    lineCurrent = 0;
    singleBulbCurrent = 0;
    seriesBulbCurrent = 0;
  }

  Serial.println("========== READINGS ==========");

  Serial.print("LINE VOLTAGE: ");
  Serial.print(lineVoltage, 2);
  Serial.println(" V");

  Serial.print("LINE CURRENT: ");
  Serial.print(lineCurrent, 3);
  Serial.println(" A");

  Serial.print("SINGLE BULB CURRENT: ");
  Serial.print(singleBulbCurrent, 3);
  Serial.println(" A");

  Serial.print("SERIES BULB CURRENT: ");
  Serial.print(seriesBulbCurrent, 3);
  Serial.println(" A");

  Serial.println("==============================");

  delay(1000);
}
