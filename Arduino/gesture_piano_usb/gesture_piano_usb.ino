#include <Wire.h>
#include <DFRobot_MGC3130.h>

constexpr uint8_t PIN_TS = 2;
constexpr uint8_t PIN_MCLR = 4;
constexpr uint8_t PIN_AUDIO = 25;
constexpr uint8_t PIN_SDA = 21;
constexpr uint8_t PIN_SCL = 22;

constexpr uint8_t LEDC_CHANNEL = 0;
constexpr uint8_t LEDC_RESOLUTION_BITS = 8;
constexpr uint16_t LEDC_BASE_FREQUENCY = 2000;

constexpr uint8_t ZONE_COUNT = 7;
constexpr float X_SMOOTHING_ALPHA = 0.25f;
constexpr unsigned long LOOP_DELAY_MS = 10;
constexpr unsigned long RAW_STREAM_INTERVAL_MS = 50;
constexpr bool ENABLE_RAW_STREAM = true;

const uint16_t NOTE_FREQUENCIES[ZONE_COUNT] = {262, 294, 330, 349, 392, 440, 494};

// Replace these values with your measured values after the first calibration pass.
uint16_t X_MIN = 5000;
uint16_t X_MAX = 60000;
uint16_t Z_ON = 50000;
uint16_t Z_OFF = 58000;

struct SensorSample {
  bool hasPosition;
  uint16_t rawX;
  uint16_t rawY;
  uint16_t rawZ;
};

struct PianoState {
  float filteredX;
  int currentZone;
  uint16_t currentFrequency;
  bool isActive;
};

DFRobot_MGC3130 sensor(PIN_TS, PIN_MCLR);
PianoState pianoState = {32767.0f, -1, 0, false};
unsigned long lastRawStreamAt = 0;

float clampX(float rawX) {
  if (rawX < static_cast<float>(X_MIN)) {
    return static_cast<float>(X_MIN);
  }
  if (rawX > static_cast<float>(X_MAX)) {
    return static_cast<float>(X_MAX);
  }
  return rawX;
}

float smoothX(float previousX, uint16_t rawX, float alpha) {
  return previousX * (1.0f - alpha) + static_cast<float>(rawX) * alpha;
}

int zoneFromX(float rawX) {
  const float clampedX = clampX(rawX);
  const float span = static_cast<float>((X_MAX > X_MIN) ? (X_MAX - X_MIN) : 1);
  const float normalized = (clampedX - static_cast<float>(X_MIN)) / span;
  int zone = static_cast<int>(normalized * static_cast<float>(ZONE_COUNT));
  if (zone < 0) {
    zone = 0;
  }
  if (zone >= static_cast<int>(ZONE_COUNT)) {
    zone = ZONE_COUNT - 1;
  }
  return zone;
}

void startToneForZone(int zone) {
  ledcWriteTone(LEDC_CHANNEL, NOTE_FREQUENCIES[zone]);
}

void stopTone() {
  ledcWriteTone(LEDC_CHANNEL, 0);
}

void setIdleState(float filteredX) {
  pianoState.filteredX = filteredX;
  pianoState.currentZone = -1;
  pianoState.currentFrequency = 0;
  pianoState.isActive = false;
}

void printConfig() {
  Serial.println("gesture_piano_usb ready");
  Serial.print("Pins  TS=");
  Serial.print(PIN_TS);
  Serial.print(" MCLR=");
  Serial.print(PIN_MCLR);
  Serial.print(" SDA=");
  Serial.print(PIN_SDA);
  Serial.print(" SCL=");
  Serial.println(PIN_SCL);
  Serial.print("Calibration  X_MIN=");
  Serial.print(X_MIN);
  Serial.print(" X_MAX=");
  Serial.print(X_MAX);
  Serial.print(" Z_ON=");
  Serial.print(Z_ON);
  Serial.print(" Z_OFF=");
  Serial.println(Z_OFF);
}

SensorSample readSensorSample() {
  sensor.sensorDataRecv();

  if (!sensor.havePositionInfo()) {
    return {false, 0, 0, 0};
  }

  return {
    true,
    sensor.getPositionX(),
    sensor.getPositionY(),
    sensor.getPositionZ(),
  };
}

void maybePrintRaw(const SensorSample &sample) {
  if (!ENABLE_RAW_STREAM) {
    return;
  }

  const unsigned long now = millis();
  if (now - lastRawStreamAt < RAW_STREAM_INTERVAL_MS) {
    return;
  }

  lastRawStreamAt = now;

  if (!sample.hasPosition) {
    Serial.println("RAW X:- Y:- Z:- ACTIVE:0");
    return;
  }

  Serial.print("RAW X:");
  Serial.print(sample.rawX);
  Serial.print(" Y:");
  Serial.print(sample.rawY);
  Serial.print(" Z:");
  Serial.print(sample.rawZ);
  Serial.print(" FX:");
  Serial.print(pianoState.filteredX, 1);
  Serial.print(" ACTIVE:");
  Serial.println(pianoState.isActive ? 1 : 0);
}

void maybePrintZoneChange(int zone) {
  Serial.print("Zone: ");
  Serial.print(zone + 1);
  Serial.print(" Freq: ");
  Serial.println(NOTE_FREQUENCIES[zone]);
}

void updatePianoState(const SensorSample &sample) {
  if (!sample.hasPosition) {
    if (pianoState.isActive) {
      stopTone();
    }
    setIdleState(pianoState.filteredX);
    return;
  }

  const float nextFilteredX = pianoState.isActive
    ? smoothX(pianoState.filteredX, sample.rawX, X_SMOOTHING_ALPHA)
    : static_cast<float>(sample.rawX);

  pianoState.filteredX = nextFilteredX;

  if (sample.rawZ >= Z_OFF) {
    if (pianoState.isActive) {
      stopTone();
    }
    setIdleState(nextFilteredX);
    return;
  }

  if (sample.rawZ <= Z_ON) {
    const int nextZone = zoneFromX(nextFilteredX);

    if (!pianoState.isActive || nextZone != pianoState.currentZone) {
      startToneForZone(nextZone);
      maybePrintZoneChange(nextZone);
    }

    pianoState.currentZone = nextZone;
    pianoState.currentFrequency = NOTE_FREQUENCIES[nextZone];
    pianoState.isActive = true;
    return;
  }

  // In the hysteresis window we keep the current tone and active state unchanged.
}

void setup() {
  Serial.begin(115200);
  Wire.begin(PIN_SDA, PIN_SCL);

  ledcSetup(LEDC_CHANNEL, LEDC_BASE_FREQUENCY, LEDC_RESOLUTION_BITS);
  ledcAttachPin(PIN_AUDIO, LEDC_CHANNEL);
  stopTone();

  while (!sensor.begin()) {
    Serial.println("begin error");
    delay(200);
  }

  printConfig();
}

void loop() {
  const SensorSample sample = readSensorSample();
  updatePianoState(sample);
  maybePrintRaw(sample);
  delay(LOOP_DELAY_MS);
}
