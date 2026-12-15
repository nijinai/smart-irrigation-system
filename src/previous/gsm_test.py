import machine
import time

# Using first two pins of Pico for UART0
tx_pin = 0  # GP0 = Pin 1 (TX)
rx_pin = 1  # GP1 = Pin 2 (RX)

# Initialize UART0
uart = machine.UART(0, baudrate=9600, tx=machine.Pin(tx_pin), rx=machine.Pin(rx_pin))

def send_at_command(cmd):
    print("Sending:", cmd)
    uart.write(cmd + '\r\n')  # Send command with carriage return and newline
    time.sleep(2)  # Wait for GSM module to respond

    if uart.any():  # Check if data is available
        response = uart.read()
        print("Response:", response.decode('utf-8', errors='ignore'))
    else:
        print("No response received")

# --- Main Program ---

print("Waiting for GSM module to initialize...")
time.sleep(5)  # Give GSM module time to boot

# Test basic communication
send_at_command('AT')         # Should return "OK"
send_at_command('AT+CSQ')     # Check signal strength
send_at_command('AT+CPIN?')   # Check SIM status
