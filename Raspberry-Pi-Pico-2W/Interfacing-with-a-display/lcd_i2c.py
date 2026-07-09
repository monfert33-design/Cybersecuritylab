import time

class I2cLcd:
    def __init__(self, i2c, i2c_addr, num_lines, num_columns):
        self.i2c = i2c
        self.i2c_addr = i2c_addr
        self.num_lines = num_lines
        self.num_columns = num_columns
        self.backlight = 0x08
        
        # Mandatory initialization sequence for the LCD screen
        self.hal_write_init_nibble(0x30)
        time.sleep(0.005) # 5ms
        self.hal_write_init_nibble(0x30)
        time.sleep(0.001) # 1ms
        self.hal_write_init_nibble(0x30)
        time.sleep(0.001)
        self.hal_write_init_nibble(0x20)
        time.sleep(0.001)
        
        # Hardware configuration commands
        self.hal_write_command(0x28) # 4-bit mode, 2 lines, 5x8 font
        self.hal_write_command(0x0C) # Display on, cursor off, blink off
        self.hal_write_command(0x06) # Increment cursor
        self.clear()

    def hal_write_init_nibble(self, nibble):
        self.hal_write_byte(nibble)

    def hal_write_byte(self, val):
        # Request permission to use the I2C bus
        while not self.i2c.try_lock():
            pass
        try:
            self.i2c.writeto(self.i2c_addr, bytearray([val | self.backlight]))
            self.i2c.writeto(self.i2c_addr, bytearray([val | 0x04 | self.backlight]))
            self.i2c.writeto(self.i2c_addr, bytearray([val | self.backlight]))
        finally:
            # Release the I2C bus
            self.i2c.unlock()

    def hal_write_command(self, cmd):
        self.hal_write_byte(cmd & 0xF0)
        self.hal_write_byte((cmd << 4) & 0xF0)

    def hal_write_data(self, data):
        self.hal_write_byte((data & 0xF0) | 0x01)
        self.hal_write_byte(((data << 4) & 0xF0) | 0x01)

    def clear(self):
        self.hal_write_command(0x01)
        time.sleep(0.002) # 2ms

    def move_to(self, cursor_x, cursor_y):
        addr = cursor_x & 0x3F
        if cursor_y == 1:
            addr += 0x40
        self.hal_write_command(0x80 | addr)

    def putstr(self, string):
        for char in string:
            self.hal_write_data(ord(char))
