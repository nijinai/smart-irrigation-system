from machine import ADC, Pin
import time

# Setup ADC inputs for each sensor
sensor1 = ADC(26)  # GP26
sensor2 = ADC(27)  # GP27
sensor3 = ADC(28)  # GP28

# Setup relay output
relay = Pin(7, Pin.OUT)

# Threshold for soil dryness (adjust after testing)
threshold = 30000  # out of 65535

while True:
    # Read moisture levels
    moisture1 = sensor1.read_u16()
    moisture2 = sensor2.read_u16()
    moisture3 = sensor3.read_u16()

    print(f"Sensor1: {moisture1}, Sensor2: {moisture2}, Sensor3: {moisture3}")

    # If any sensor is below threshold → soil is dry → turn pump ON
    if moisture1 < threshold or moisture2 < threshold or moisture3 < threshold:
        relay.value(1)
        print("Pump ON - Soil is dry")
    else:
        relay.value(0)
        print("Pump OFF - Soil is wet")

    time.sleep(1)