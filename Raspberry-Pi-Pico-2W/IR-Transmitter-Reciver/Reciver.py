import machine
import time

# Configure pin 14 as an input to "listen"
# We use PULL_UP because IR receivers keep the data line HIGH by default
receiver = machine.Pin(14, machine.Pin.IN, machine.Pin.PULL_UP)

def capture_ir_signal(pin):
    timings = []
    
    # Wait for the signal to drop to 0 (this indicates IR light is being received)
    while pin.value() == 1:
        pass
    
    # Capture up to 100 state changes (more than enough for most remotes)
    for _ in range(100):
        # Measure how many microseconds the pin stays LOW (Light detected / Mark)
        pulse_low = machine.time_pulse_us(pin, 0, 15000)
        
        # Measure how many microseconds the pin stays HIGH (IR silence / Space)
        pulse_high = machine.time_pulse_us(pin, 1, 15000)
        
        # If the function returns an error (< 0), it means the remote stopped transmitting
        if pulse_low < 0 or pulse_high < 0:
            break
            
        timings.append(pulse_low)
        timings.append(pulse_high)
        
    return timings

print("========== IR Sniffer Started ==========")
print("Point a remote control at the receiver and press a button...")

while True:
    # When the pin drops to 0, it means an infrared signal has arrived!
    if receiver.value() == 0:
        print("\n[+] Capturing signal...")
        raw_code = capture_ir_signal(receiver)
        
        # Filter the output to avoid capturing random background noise from the room
        if len(raw_code) > 10: 
            print("Capture successful! Here is the raw digital footprint of the button:")
            print(raw_code)
            print("----------------------------------------")
            
        time.sleep(1) # Wait 1 second before allowing another capture
