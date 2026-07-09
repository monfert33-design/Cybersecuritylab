# BadUSB 

Before starting this project, ensure you have completed the "First Contact" guide. If you haven't, I highly recommend doing so first to understand how to flash the CircuitPython firmware and upload code to your Raspberry Pi Pico.

1. **Install the `adafruit_hid` Library:** First, you need to download the library bundle from the official website: [https://circuitpython.org/libraries]. After downloading it, extract the ZIP file and search inside its `lib` folder for the folder named `adafruit_hid`. Once found, create a new folder named exactly `lib` on the root of your Raspberry Pi's `CIRCUITPY` drive (if it doesn't already exist) and drag the `adafruit_hid` folder into it.

2. **The Windows Script (`Windows.py`):** This script uses the library you just installed. I recommend reading through the code to understand how keystrokes are simulated. The provided code is a basic example that automatically opens Notepad and types a simple payload message.

3. **The Android Script (`Android.py`):** This script is similar to the Windows version, but targeting mobile devices. Keep in mind that you need to know how specific Android manufacturer interfaces (like MIUI, realme UI, Samsung One UI, etc.) handle keyboard shortcuts to successfully execute commands.

> **Note:** To execute these HID attacks, the target device must be unlocked. If the device is locked, you would theoretically need to perform a PIN brute-force or dictionary attack to gain entry, which is significantly more complex and time-consuming.
