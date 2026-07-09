import board
import busio
import time
# Import the custom driver 
from lcd_i2c import I2cLcd

# 1. Configure the hardware (Pins GP26 as SDA and GP27 as SCL)
i2c = busio.I2C(scl=board.GP27, sda=board.GP26, frequency=400000)

# 2. Initialize the display
# Pass the I2C connection, address 0x27, 2 rows, and 16 columns
lcd = I2cLcd(i2c, 0x27, 2, 16) 

# 3. The "Hello World"
lcd.clear()                # a) Clear the screen first
lcd.move_to(0, 0)          # b) Set cursor position: column (x), row (y)
lcd.putstr("Hello World!") # c) Print the text
