import time
import board
import digitalio

# Set up the pin (GP15) as an output
led = digitalio.DigitalInOut(board.GP15)
led.direction = digitalio.Direction.OUTPUT

def main(): 
    while True:
        # Turn the LED on
        led.value = True
        time.sleep(0.5)
        
        # Turn the LED off
        led.value = False
        time.sleep(0.5)

main() 
