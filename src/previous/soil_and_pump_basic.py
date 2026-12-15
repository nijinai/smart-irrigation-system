from machine import ADC, Pin
import time
sensor1=ADC(26)#GP26
sensor2 = ADC(27)  # GP27

# Setup relay output
relay = Pin(7, Pin.OUT)

# Threshold for soil dryness (adjust after testing)
threshold = 50000  # out of 65535

while True:
    # Read moisture levels
    moisture1 = sensor1.read_u16()
    moisture2 = sensor2.read_u16()
    avg=(moisture1+moisture2)//2

    # Print sensor values
    print(f"Sensor1: {moisture1}, Sensor2: {moisture2}, Average: {avg}, Threshold: {threshold}")

    # Compare each sensor individually
    if avg < threshold:
        relay.value(1)
        print("Pump OFF - Soil is wet")
    else:
        relay.value(0)
        print("Pump ON - Soil is dry")

    time.sleep(1)  # Wait 1 second before next reading
