# 🌱 Smart Wireless Automated Irrigation System

A low-cost irrigation controller built on the **Raspberry Pi Pico W**. It reads two capacitive soil-moisture sensors, checks the **rain forecast over WiFi**, and switches a relay-driven water pump only when the soil is dry and rain is unlikely.

> 🏆 **Best Design Award** — SAEINDIA Southern Section National Level Competition on Embedded Systems, 2025 (Christ College of Engineering)

**Team Innovis:** Nijin Sreeni, Thejas Wilson, Sukritha Krishna, V K Adithyan, Veena Balachandran

![Controller box](images/controller-box.jpg)

---

## ✨ Features

- 💧 **Soil-aware pumping** — two capacitive sensors on ADC0/ADC1, averaged to reduce noise
- 🌧️ **Weather-aware** — fetches today's chance of rain from WeatherAPI and skips watering when rain is likely (> 60 %)
- 🔢 **Keypad + LCD interface** — pick a mode from a 4×4 keypad, read status on a 16×2 I2C LCD
- 🕹️ **Manual override** — turn the pump on or off by hand
- 🔁 **WiFi reconnect** from the menu without rebooting
- 🧱 **Printable enclosure** — STL files for the 3D-printed parts

## 🎛️ Modes (keypad)

| Key | Mode | What it does |
|---|---|---|
| `1` | Soil mode | Pump follows the soil reading continuously until `#` is pressed |
| `2` | Rain mode | Shows today's rain probability vs. the threshold |
| `3` | Smart mode | Irrigates once **only if** soil is dry **and** rain chance < 60 % |
| `4` / `5` | Manual | Pump ON / OFF |
| `6` | Reconnect | Reconnects WiFi |
| `#` | Back | Returns to the menu |

## 🧠 How it works

```
 Capacitive soil sensors ×2 ─┐
                             ├─► Raspberry Pi Pico W ──► Relay ──► Water pump
 WeatherAPI (via WiFi) ──────┤          │
 4×4 keypad ─────────────────┘          └──► 16×2 I2C LCD
```

Smart mode (`3`): `average(soil1, soil2) ≥ 50000` (dry) **and** `rain probability < 60 %` → pump runs for `PUMP_RUNTIME` seconds, then stops.
For these capacitive sensors a **higher raw ADC value means drier soil**; tune `MOISTURE_THRESHOLD` after calibrating in your own soil.

## 🔧 Hardware

See [`docs/components.md`](docs/components.md) for the full list and pin map.

| Component | Purpose |
|---|---|
| Raspberry Pi Pico W | Controller + WiFi |
| 2 × capacitive soil moisture sensor | Soil moisture |
| 5 V relay module (active-LOW) + water pump | Irrigation |
| 16×2 LCD with I2C backpack | Status display |
| 4×4 matrix keypad | User input |

Wiring: [`hardware/circuit-diagram.jpg`](hardware/circuit-diagram.jpg)

![Circuit diagram](hardware/circuit-diagram.jpg)

## 🚀 Getting started

1. Flash **MicroPython** on the Pico W and open it in **Thonny**.
2. Copy `src/code.py` to the Pico as `main.py`.
3. Add the two helper drivers it imports — `i2c_lcd.py` (I2C LCD) and `keypad.py` (matrix keypad). They are **not** in this repo.
4. Edit the settings at the top of the file:

```python
SSID = "your-wifi-name"
PASSWORD = "your-wifi-password"
API_KEY = "your-weatherapi-key"     # free key from weatherapi.com
LAT, LON = "10.3333", "76.2333"     # your location
MOISTURE_THRESHOLD = 50000          # raw ADC value (0–65535) — calibrate!
```

> ⚠️ Never commit your real WiFi password or API key. Keep them in a local copy of the file.

5. Wire it up as in the circuit diagram and power on.

## 📁 Repository structure

```
smart-irrigation-system/
├── src/
│   ├── code.py                  # Final program (MicroPython)
│   └── previous/                # Earlier development steps
│       ├── soil_and_pump_basic.py
│       ├── soil_sensors_3ch.py
│       └── gsm_test.py          # GSM (UART) SMS prototype
├── hardware/
│   ├── circuit-diagram.jpg
│   └── 3d-designs/              # STL files for the enclosure
├── docs/
│   ├── Poster.pdf               # Competition poster
│   └── components.md            # Parts list and pin map
├── images/                      # Build and demo photos
├── LICENSE
└── README.md
```

## 📸 Gallery

| | |
|---|---|
| ![Working setup](images/working-setup.jpg) | ![Plant tray test](images/working-setup-plant-tray.jpg) |
| ![Daylight test](images/working-setup-daylight.jpg) | ![Controller front](images/controller-box-front.jpg) |

## 🔭 Future work

- Temperature and nutrient (NPK) sensing for crop-specific irrigation
- GSM alerts and remote monitoring in the main program
- Hysteresis (separate start/stop thresholds) to avoid rapid relay switching
- Cloud logging / web dashboard

## 👨‍💻 Author

**Nijin Sreeni** — B.Tech Electronics & Communication Engineering, Christ College of Engineering (KTU)

- 🌐 Portfolio: [nijinai.github.io/nijinsreeni.github.io](https://nijinai.github.io/nijinsreeni.github.io/)
- 💼 LinkedIn: [linkedin.com/in/nijinsreeni](https://www.linkedin.com/in/nijinsreeni)
- 🐙 GitHub: [github.com/nijinai](https://github.com/nijinai)

## 📄 License

Released under the [MIT License](LICENSE).
