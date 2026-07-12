
#include <WiFi.h>
#include <PubSubClient.h>
#include <DHT.h>
#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEServer.h>

#define DHTPIN 4
#define DHTTYPE DHT11
#define PIR_PIN 27
#define IR_PIN 26
#define MQ_SMOKE 34
#define MQ_GAS 35
#define TRIG 32
#define ECHO 33

DHT dht(DHTPIN, DHTTYPE);

BLECharacteristic *pCharacteristic;

const char* ssid = "CHARANMANIKYAM 2287";
const char* password = "Arepally@2006";
const char* mqtt_server = "10.12.179.120";

WiFiClient espClient;
PubSubClient client(espClient);

void setup_wifi()
{
  WiFi.begin(ssid, password);

  Serial.print("Connecting to WiFi");

  while (WiFi.status() != WL_CONNECTED)
  {
    delay(500);
    Serial.print(".");
  }

  Serial.println(" Connected");
}

void reconnect()
{
  while (!client.connected())
  {
    Serial.println("Connecting to MQTT...");

    if (client.connect("ESP32_Node"))
    {
      Serial.println("MQTT connected");
    }
    else
    {
      delay(2000);
    }
  }
}

float readDistance()
{
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  long duration = pulseIn(ECHO, HIGH);

  float distance = duration * 0.034 / 2;

  return distance;
}

void setup()
{
  Serial.begin(115200);

  dht.begin();

  pinMode(PIR_PIN, INPUT);
  pinMode(IR_PIN, INPUT);

  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);

  setup_wifi();

  client.setServer(mqtt_server, 1883);

  BLEDevice::init("SmartBuildingSensor");

  BLEServer *pServer = BLEDevice::createServer();

  BLEService *pService = pServer->createService("1234");

  pCharacteristic = pService->createCharacteristic(
                     "5678",
                     BLECharacteristic::PROPERTY_READ |
                     BLECharacteristic::PROPERTY_NOTIFY
                   );

  pService->start();

  BLEDevice::getAdvertising()->start();
}

void loop()
{
  if (!client.connected())
    reconnect();

  client.loop();

  float temperature = dht.readTemperature();
  float humidity = dht.readHumidity();

  int motion = digitalRead(PIR_PIN);
  int door = digitalRead(IR_PIN);

  int smokeLevel = analogRead(MQ_SMOKE);
  int gasLevel = analogRead(MQ_GAS);

  float distance = readDistance();

  String payload = "{";

  payload += "\"temperature\":";
  payload += temperature;

  payload += ",\"humidity\":";
  payload += humidity;

  payload += ",\"motion\":";
  payload += motion;

  payload += ",\"door\":";
  payload += door;

  payload += ",\"smoke\":";
  payload += smokeLevel;

  payload += ",\"gas\":";
  payload += gasLevel;

  payload += ",\"distance\":";
  payload += distance; 

  payload += "}";

  Serial.println(payload);

  client.publish("building/sensors", payload.c_str());

  pCharacteristic->setValue(payload.c_str());
  pCharacteristic->notify();

  delay(5000);
}