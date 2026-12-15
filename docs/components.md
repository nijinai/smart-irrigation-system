# Components & Pin Map

## Hardware

| Component | Qty | Purpose |
|---|---|---|
| Raspberry Pi Pico W (RP2040 + CYW43439 WiFi) | 1 | Main controller, WiFi for weather API |
| Capacitive soil moisture sensor (v1.2 / v2.0) | 2 | Soil moisture, averaged for stability |
| 5 V relay module (active-LOW) | 1 | Switches the water pump |
| Water pump | 1 | Delivers water through tubing |
| 16×2 character LCD with I2C backpack (address `0x27`) | 1 | Status and mode menu |
| 4×4 matrix keypad | 1 | Mode selection and manual control |
| GSM module (SIM800-class, UART) | 1 | Prototyped in `src/previous/gsm_test.py` for SMS alerts |
| 3D-printed enclosure parts | - | See `hardware/3d-designs/` |

## Pin map (Pico W, from `src/code.py`)

| Signal | GPIO |
|---|---|
| Soil sensor 1 (ADC0) | GP26 |
| Soil sensor 2 (ADC1) | GP27 |
| Relay (active-LOW: 0 = ON, 1 = OFF) | GP7 |
| LCD I2C SDA | GP0 |
| LCD I2C SCL | GP1 |
| Keypad rows | GP2, GP3, GP4, GP5 |
| Keypad columns | GP6, GP8, GP9, GP10 |
| GSM UART (prototype only) | GP0 / GP1 (UART0) |

> The GSM prototype shares GP0/GP1 with the LCD, so they were tested separately.

## Software

- **MicroPython** on the Pico W, developed in **Thonny**
- `machine`, `network`, `urequests` (built in)
- `i2c_lcd` (I2C LCD driver) and `keypad` (matrix keypad driver) — **not included in this repo**, add them to the Pico alongside `code.py`
- [WeatherAPI.com](https://www.weatherapi.com/docs/) free forecast endpoint for daily rain probability

## References

- Raspberry Pi Pico W getting started: https://www.raspberrypi.com/documentation/microcontrollers/pico.html
- Capacitive soil moisture sensor: https://wiki.seeedstudio.com/Capacitive_Soil_Moisture_Sensor_V1.2/
- 16×2 LCD with I2C: https://www.electronicshub.org/16x2-lcd-with-i2c/
