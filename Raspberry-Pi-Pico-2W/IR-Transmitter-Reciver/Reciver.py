import board
import pulseio
import time

# Configure the IR receiver on pin GP14
# We set idle_state=True because IR receivers keep the data line HIGH by default
receiver = pulseio.PulseIn(board.GP14, maxlen=200, idle_state=True)

print("========== IR Sniffer Started ==========")
print("Point a remote control at the receiver and press a button...")

while True:
    # Check if the hardware has captured pulses in the background
    if len(receiver) > 0:
        # Wait a fraction of a second to ensure the entire signal has finished arriving
        time.sleep(0.2)
        
        # Pause the receiver so we can safely read the data
        receiver.pause()
        
        # Filter the output to avoid capturing random background noise from the room
        if len(receiver) > 10: 
            print("\n[+] Capturing signal...")
            
            # Extract the raw timings from the hardware buffer into a Python list
            raw_code = [receiver[i] for i in range(len(receiver))]
            
            print("Capture successful! Here is the raw digital footprint of the button:")
            print(raw_code)
            print("----------------------------------------")
            
        # Clear the old data and resume listening for the next button press
        receiver.clear()
        receiver.resume()
