# IR Transmitter and Receiver

Before starting this project, ensure you have completed the "First Contact" guide. If you haven't, I highly recommend doing so first to understand how to flash the CircuitPython firmware and upload code to your Raspberry Pi Pico.

1. **Connect the IR LED and Receiver to the Raspberry Pi:** First, you need to wire the components to the board. 
   * **For the IR LED:** Connect the long leg (anode) to a GPIO pin, and the short leg (cathode) to a resistor. Then, connect the other end of the resistor to any GND pin.
   * **For the IR Receiver (VS1838B):** Hold the component facing you (looking directly at the plastic dome with the metal grid). The right leg connects to **3V3(OUT)** (do not use 5V!), the center leg connects to GND, and the left leg connects to your chosen GPIO input pin.

2. **The Receiver Script (`Receiver.py`):** This script configures the input GPIO pin and uses CircuitPython's `pulseio.PulseIn` to "listen" for incoming infrared signals in the background. When you press a button on a remote control, it captures the raw IR timing data (Marks and Spaces) and prints the array to the Thonny console so you can copy it.

3. **The Transmitter Script (`Transmitter.py`):** This script uses the `pulseio.PulseOut` engine to fire the IR LED at the standard remote control frequency (38 kHz). To use it, you must paste the raw IR array you captured into the code. Thanks to CircuitPython, the hardware (PIO) takes over the transmission to guarantee perfect precision and zero latency, completely eliminating the need for manual memory management.

> **Note:** To successfully complete this exercise, this guide uses the **VS1838B** receiver and a generic IR LED. If you are using different models, keep in mind that the pinout connections might be different. Always check the datasheet!
