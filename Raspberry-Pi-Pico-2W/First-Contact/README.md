# First Contact: Blinking an LED

The first step upon acquiring a Raspberry Pi Pico 2 W is to verify its proper functionality. To accomplish this, you must follow the essential setup process below:

1. **Install the CircuitPython Firmware:** To execute Python scripts on the microcontroller with built-in USB support, you must first install the appropriate firmware from the official website: [https://circuitpython.org/downloads]. Search for your specific board (Raspberry Pi Pico W or Pico 2 W) and download the latest stable `.uf2` file.

2. **Flash the Firmware onto the Board:** Press and hold the **BOOTSEL** button while connecting the Raspberry Pi to your computer via USB. Once connected, release the button. A new mass storage volume (usually named `RPI-RP2`) will appear on your computer. Drag and drop the downloaded firmware (`.uf2` file) into this folder. Afterward, the board will automatically reboot and a new drive named **`CIRCUITPY`** will appear on your system.

3. **Set Up the IDE:** To write and upload scripts to the Raspberry Pi, you will need a suitable Integrated Development Environment (IDE). Download and install **Thonny** from its official website: [https://thonny.org].

4. **Execute the Script:** Open Thonny and ensure your Raspberry Pi is connected. Click on the interpreter located in the bottom-right corner of the Thonny window and change it to **CircuitPython (generic)**. Open the script provided in this folder. To make the code run automatically every time the board receives power, save the script directly into the root of the `CIRCUITPY` drive and name it exactly **`code.py`**. You can also test the code immediately by clicking the **Run** button (the green play icon) or by pressing **F5**.

> **Note:** To successfully complete this exercise, you will require an external LED and a resistor (e.g., 220Ω) to properly assemble the circuit on the GP15 pin.
