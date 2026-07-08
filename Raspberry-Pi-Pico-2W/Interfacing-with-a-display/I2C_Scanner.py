import machine

# Configure the hardware (Pins GP0 and GP1)
sda_pin = machine.Pin(0)
scl_pin = machine.Pin(1)
i2c = machine.I2C(0, sda=sda_pin, scl=scl_pin, freq=400000)

print("Scanning the I2C bus...")
devices = i2c.scan()

if len(devices) == 0:
    print("No I2C devices found.")
else:
    print("I2C devices found!")
    for device in devices:
        print("Decimal Address: ", device, " | Hexadecimal Address: ", hex(device))
