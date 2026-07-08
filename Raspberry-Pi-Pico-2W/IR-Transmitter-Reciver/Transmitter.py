import machine
import time
import gc

# 1. Configure the PWM "cannon" on pin GP15
emitter_pin = machine.Pin(15)
pwm = machine.PWM(emitter_pin)

# Set the frequency to 38 kHz (the standard for most IR remotes)
pwm.freq(38000) 
pwm.duty_u16(0) # Keep the LED off initially

# 2. THE AMMUNITION: Insert your captured raw IR data here
# NOTE: Replace this placeholder array with the timings captured by your IR Sniffer
ir_code = [
    # REPLACE THIS LINE WITH YOUR OWN RAW IR ARRAY, e.g.:
    # 3905, 3880, 557, 1890, 573, 1891, 542...
]

# Optimized function to eliminate MicroPython execution latency (lag)
def transmit_ir_signal(timings):
    length = len(timings)
    
    # Disable Garbage Collection so memory management doesn't interrupt the IR burst
    gc.disable() 
    
    # Iterate through the list in pairs (Mark, Space) without complex math
    for i in range(0, length - 1, 2):
        pwm.duty_u16(32768)      # Turn ON (Mark) at 50% duty cycle
        time.sleep_us(timings[i])
        pwm.duty_u16(0)          # Turn OFF (Space)
        time.sleep_us(timings[i+1])
        
    # If the signal array length is odd (ends with a Mark), fire the last pulse
    if length % 2 != 0:
        pwm.duty_u16(32768)
        time.sleep_us(timings[-1])
        pwm.duty_u16(0)
        
    # Re-enable Garbage Collection once the transmission is done
    gc.enable()

print("IR Transmitter Ready.")
time.sleep(2)

print("Firing signal...")
# Fire the signal 3 times in a row with a tiny pause, just like a real remote does
for _ in range(3):
    transmit_ir_signal(ir_code)
    time.sleep_ms(25)

print("Pew pew! Signal sent successfully.")
