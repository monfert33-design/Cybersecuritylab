
import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

# 1. Grace period so Android recognizes the OTG connection
time.sleep(2)

keyboard = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(keyboard)

# 2. THE ATTACK: Native Android shortcut (GUI + B = Browser)
# Other useful shortcuts: GUI+C (Contacts), GUI+E (Email), GUI+M (Maps)
keyboard.press(Keycode.GUI, Keycode.B)
time.sleep(0.1)
keyboard.release_all()

# 3. Wait for the browser app to open and load
time.sleep(3.0)

# 4. Type the search query and press ENTER
layout.write("What is a Rubber Ducky attack")
time.sleep(0.5)
keyboard.send(Keycode.ENTER)
