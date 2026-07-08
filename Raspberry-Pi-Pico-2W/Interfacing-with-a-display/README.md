# Interfacing with an I2C LCD Display

Before starting this project, ensure you have completed the "First Contact" guide. If you haven't, I highly recommend doing so first to understand how to flash the firmware and upload code to your Raspberry Pi Pico.

1. **Connect the display to the Raspberry Pi:** First, identify the correct pins on your Pico. Connect the display's VCC to the **VBUS** pin (do not use the 3V3 pin, as its voltage is too low for this screen) and GND to any Ground pin. Next, select two GPIO pins for the data lines (SDA and SCL) and connect them using jumper wires. You can consult the Raspberry Pi Pico pinout diagram online for reference.

2. **Find the I2C Address of your display:** Since the display is an external component, the Pico needs to know its specific hexadecimal address to communicate with it. To find this, run the `I2C_Scanner.py` script. This code will scan the selected GPIO pins and print the display's address to the console. Write this value down, as you will need it later.

3. **Install the Driver:** The Raspberry Pi needs a specific driver to speak with the display. For this, we use the `lcd_i2c.py` file. I recommend reading through the code to understand how it receives and processes information. To use it, connect your Pico and save this file directly into the Raspberry Pi's internal memory using Thonny.

4. **Execute the Script:** Now you are ready to send text to the display. Open `main.py` to see how the words are passed and how the Pico is configured. Run the script to see your text appear on the screen!

> **Note:** This guide uses the **1602 I2C** display. If you are using a different model, you will likely need to search the internet for a different driver.
