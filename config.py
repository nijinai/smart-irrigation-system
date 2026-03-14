# ─────────────────────────────────────────
#  Smart Irrigation System — Configuration
# ─────────────────────────────────────────

# WiFi Credentials
WIFI_SSID     = "your_wifi_name"
WIFI_PASSWORD = "your_wifi_password"

# Sensor Thresholds
MOISTURE_THRESHOLD = 40    # % — pump activates below this value
PUMP_ON_DURATION   = 10    # seconds — how long pump stays ON per cycle
POLL_INTERVAL      = 5     # seconds — how often sensors are read

# GPIO Pin Assignments
MOISTURE_SENSOR_PIN = 26   # ADC0 on Pico W
DHT_SENSOR_PIN      = 15   # GPIO pin for DHT11/DHT22
RELAY_PIN           = 14   # GPIO pin for relay module

# Web Server
WEB_SERVER_PORT = 80
