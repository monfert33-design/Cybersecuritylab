import board
import pwmio
import pulseio
import array
import time

# 1. Configure the PWM "cannon" carrier wave on pin GP15
# We set the frequency to 38 kHz 
emitter = pulseio.PulseOut(board.GP15, frequency=38000, duty_cycle=32768)

# 2. THE AMMUNITION: Insert your captured raw IR data here
# NOTE: Replace this placeholder array with the timings captured by your IR Sniffer
ir_code = [
    # REPLACE THIS LINE WITH YOUR OWN RAW IR ARRAY, e.g.:
    # 3905, 3880, 557, 1890, 573, 1891, 542...
]

# 3. Optimize the ammunition for hardware transmission
# CircuitPython requires the data to be in a C-style array of unsigned shorts ('H')
# This guarantees that the hardware PIO chip fires the laser with zero latency.
target_signal = array.array('H', ir_code)

print("IR Transmitter Ready.")
time.sleep(2)

print("Firing signal...")

# Fire the signal 3 times in a row with a tiny pause, just like a real remote does
for _ in range(3):
    emitter.send(target_signal)
    time.sleep(0.025) # 25ms pause (time.sleep takes seconds in CircuitPython)

print("Pew pew! Signal sent successfully.")
