import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

# 1. Wait 2 seconds so the PC can recognize the Raspberry Pi
time.sleep(2)

# 2. Initialize the keyboard
keyboard = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(keyboard)

# 3. The attack
# Press the Windows key and R (opens the "Run" dialog)
keyboard.press(Keycode.GUI, Keycode.R)
time.sleep(0.1)
keyboard.release_all() # Release the keys!

# Wait for the "Run" window to open
time.sleep(1.0)

# Type the command (open notepad) and press Enter (\n)
layout.write("notepad\n") 
time.sleep(2)

# Write the payload message
layout.write("You have been hacked by a Raspberry Pi Pico.\n")
layout.write("This is a functional BadUSB attack.\n")
