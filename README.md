# 🌱 Smart Wireless AI Irrigation System

An intelligent, automated irrigation system built on the **Raspberry Pi Pico W** that monitors soil moisture and environmental conditions in real time, and automatically controls a water pump via relay — all accessible through a **live web dashboard** over WiFi.

> 🏆 \*\*Best Design Award\*\* — SAEINDIA Southern Section National Level Competition on Embedded Systems, 2025

\---

## 📸 Demo

<!-- Add your project photos here -->

> \_Photos and demo screenshots in the `/images` folder\_

\---

## 🔧 Features

* 📡 **Real-time monitoring** of soil moisture, temperature, and humidity
* 💧 **Automatic pump control** via relay based on sensor thresholds
* 🌐 **Web dashboard** accessible from any browser on the same WiFi network
* ⚡ **Low power** embedded design using Raspberry Pi Pico W
* 🔄 **Continuous polling** with configurable irrigation thresholds

\---

## 🛠️ Hardware Components

|Component|Purpose|
|-|-|
|Raspberry Pi Pico W|Main microcontroller + WiFi|
|Soil Moisture Sensor|Detects soil water level|
|DHT11 |Measures temperature \& humidity|
|Relay Module|Controls water pump ON/OFF|
|Water Pump (12V)|Pumps water to irrigation lines|
|Jumper Wires + Breadboard|Prototyping connections|
|Power Supply|Powers the system|

\---

## 📁 Repository Structure

```
smart-irrigation-system/
├── src/
│   ├── main.py              # Main program entry point
│   ├── sensors.py           # Soil moisture \& DHT sensor reads
│   ├── relay.py             # Relay/pump control logic
│   └── web\_server.py        # WiFi web dashboard server
├── hardware/
│   └── circuit\_diagram.png  # Wiring schematic
├── images/
│   ├── project\_photo.jpg    # Physical build photos
│   └── dashboard\_screenshot.png
├── docs/
│   └── components.md        # Sensor datasheets \& references
├── config.py                # WiFi credentials \& thresholds
└── README.md
```

\---

## ⚙️ How It Works

```
Sensors (Soil Moisture + DHT11/22)
        │
        ▼
Raspberry Pi Pico W
  ├── Reads sensor values every N seconds
  ├── Compares against set thresholds
  ├── Triggers relay ON/OFF to control pump
  └── Hosts a web server over WiFi
        │
        ▼
Web Dashboard (any browser)
  └── Displays live sensor readings + pump status
```

1. The Pico W reads soil moisture and DHT sensor values continuously
2. If soil moisture drops below the threshold → relay activates → pump turns ON
3. Once moisture is sufficient → pump turns OFF automatically
4. All readings and pump status are displayed live on the web dashboard

\---

## 🚀 Getting Started

### Prerequisites

* [Thonny IDE](https://thonny.org/) 
* MicroPython firmware flashed on Raspberry Pi Pico W
* Components listed above

### Installation

1. **Clone this repository**

```bash
   git clone https://github.com/nijinai/smart-irrigation-system.git
   cd smart-irrigation-system
   ```

2. **Configure WiFi and thresholds** in `config.py`

```python
   WIFI\_SSID     = "your\_wifi\_name"
   WIFI\_PASSWORD = "your\_wifi\_password"

   MOISTURE\_THRESHOLD = 40   # % below which pump activates
   PUMP\_ON\_DURATION   = 10   # seconds pump stays ON per cycle
   ```

3. **Upload all files to Pico W** using Thonny IDE

   * Connect Pico W via USB
   * Open Thonny → select MicroPython (Raspberry Pi Pico) as interpreter
   * Upload all files from `src/` and `config.py` to the root of the Pico
4. **Wire the hardware** as per `hardware/circuit\_diagram.png`
5. **Power on** — the Pico W will connect to WiFi and display its IP address on boot. Open that IP in any browser on the same network to access the dashboard.

\---

## 📊 Web Dashboard

The built-in web server serves a live dashboard showing:

* 🌱 Soil Moisture (%)
* 🌡️ Temperature (°C)
* 💧 Humidity (%)
* ⚡ Pump Status (ON / OFF)

Access it at: `http://<pico-ip-address>/` from any device on the same WiFi.

\---

## 📐 Circuit Diagram

!\[Circuit Diagram](hardware/circuit\_diagram.png)

> Full wiring schematic available in the `/hardware` folder.

\---

## 🧠 Tech Stack

|Layer|Technology|
|-|-|
|Microcontroller|Raspberry Pi Pico W|
|Language|MicroPython|
|Sensing|ADC (soil moisture), DHT library|
|Connectivity|WiFi (built-in CYW43439)|
|Web Server|MicroPython `socket` library|
|Pump Control|GPIO → Relay module|

\---

## 👨‍💻 Author

**Nijin Sreeni**
B.Tech Electronics \& Communication Engineering, Christ College of Engineering (KTU)

* 🌐 Portfolio: [nijinai.github.io](https://nijinai.github.io/nijinsreeni.github.io/)
* 💼 LinkedIn: [linkedin.com/in/nijin-sreeni](https://www.linkedin.com/in/nijin-sreeni)
* 🐙 GitHub: [github.com/nijinai](https://github.com/nijinai)

\---

## 📄 License

This project is open source under the [MIT License](LICENSE).

