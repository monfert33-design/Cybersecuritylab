import machine
import time
# Import the custom driver created previously
from lcd_i2c import I2cLcd

# 1. Configure the hardware (Pins GP0 and GP1)
sda_pin = machine.Pin(0)
scl_pin = machine.Pin(1)
i2c = machine.I2C(0, sda=sda_pin, scl=scl_pin, freq=400000)

# 2. Initialize the display
# Pass the I2C connection, address 0x27, 2 rows, and 16 columns
lcd = I2cLcd(i2c, 0x27, 2, 16) 

# 3. The "Hello World"
lcd.clear()                # a) Clear the screen first
lcd.move_to(0, 0)          # b) Set cursor position: first number is the column (x), second is the row (y)
lcd.putstr("Hello World!") # c) Print the text
