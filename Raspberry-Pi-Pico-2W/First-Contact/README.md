# First Contact: Blinking an LED

The first step upon acquiring a Raspberry Pi Pico 2 W is to verify its proper functionality. To accomplish this, you must follow the essential setup process below:

1. **Install the MicroPython Firmware:** To execute Python scripts on the microcontroller, you must first install the appropriate firmware from the official website: [https://micropython.org/download/RPI_PICO2_W/]. Select the version that best suits your needs. You must be mindful of the architecture you intend to use (ARM or RISC-V). In this lab, we will utilize the **ARM** architecture, though RISC-V is a viable alternative if preferred.

2. **Flash the Firmware onto the Board:** Press and hold the **BOOTSEL** button while connecting the Raspberry Pi to your computer via USB. Once connected, release the button. A new mass storage volume will appear on your computer. Drag and drop the downloaded firmware (`.uf2` file) into this folder. Afterward, the board will automatically reboot and safely disconnect from the system.

3. **Set Up the IDE:** To write and upload scripts to the Raspberry Pi, you will need a suitable Integrated Development Environment (IDE). Download and install **Thonny** from its official website: [https://thonny.org].

4. **Execute the Script:** Open Thonny and reconnect the Raspberry Pi (without pressing any buttons). Ensure that the interpreter located in the bottom-right corner is set to **MicroPython (Raspberry Pi Pico)**. Open the script provided in this folder (or write your own). Finally, run the code by clicking the **Run** button (the green play icon next to the save button) or by pressing **F5**.

> **Note:** To successfully complete this exercise, you will require an external LED and a resistor (e.g., 220Ω) to properly assemble the circuit.
