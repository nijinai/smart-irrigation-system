# Components & References

## Microcontroller
- **Raspberry Pi Pico W** — RP2040 chip, built-in WiFi (CYW43439)
  - [Datasheet](https://datasheets.raspberrypi.com/picow/pico-w-datasheet.pdf)

## Sensors
- **Soil Moisture Sensor** (Capacitive or Resistive)
  - Analog output read via ADC on GPIO 26
- **DHT11 / DHT22** — Temperature & Humidity Sensor
  - Digital single-wire protocol
  - DHT11: ±2°C temp, ±5% humidity
  - DHT22: ±0.5°C temp, ±2–5% humidity

## Actuators
- **Relay Module (5V)** — Controls water pump via GPIO signal
- **Water Pump** — 5V or 12V submersible/inline pump

## MicroPython Libraries Used
- `machine` — GPIO, ADC control
- `dht` — DHT11/DHT22 sensor driver
- `network` — WiFi connectivity
- `socket` — Web server
- `utime` — Timing and delays
