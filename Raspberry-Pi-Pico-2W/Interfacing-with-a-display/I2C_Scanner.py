import board
import busio

# Configure the hardware (Pins GP0 as SDA and GP1 as SCL)
i2c = busio.I2C(scl=board.GP1, sda=board.GP0, frequency=400000)

print("Scanning the I2C bus...")

# In CircuitPython, you must lock the I2C bus before using it
while not i2c.try_lock():
    pass

try:
    devices = i2c.scan()
    if len(devices) == 0:
        print("No I2C devices found.")
    else:
        print("I2C devices found!")
        for device in devices:
            print("Decimal Address: ", device, " | Hexadecimal Address: ", hex(device))
finally:
    # Always unlock the bus when done
    i2c.unlock()
