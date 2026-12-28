# First power-up and USB

For board version 2.1. Not tested on a real board yet.

## First power-up

The factory solders the 0 Ω links R47 and R96. **Remove both before the first power-up**: then the 3.3 V
regulator U2 and the microcontroller have no power until you have checked the voltage before them.

R47 and R96 are 0805 parts on the bottom side, next to U2. Remove them, clean the pads and check that no
solder joins them. Keep the links, you need them in steps 3 and 4. Solder all parts on the top side: the
5 V converter needs its output capacitors C47 and C48.

You need a power supply with a current limit and a multimeter. Set 8 V and a limit of 0.2 A. Do not
connect motors, servos or USB. Switch the power off before you solder a link.

1. With the power off, check that there is no short circuit between GND and each of: the battery input,
   +5 V, +3.3 V. The multimeter may beep for a moment while the capacitors charge; a short circuit beeps
   all the time.
2. Switch on and measure +5 V at connector J3. The supply may reach the current limit for a moment while
   the capacitors charge. If it stays in the limit for more than a second, or +5 V is not 5.0–5.3 V, stop
   and find the fault.
3. Solder R47 back. Measure 3.3 V at the output of U2, for example on its tab. It must be 3.2–3.4 V.
4. Solder R96 back. The microcontroller now has power. Measure +3.3 V at connector J4.
5. Connect ST-Link to J26, or USB, and load the test firmware from [bringup](../bringup).

## Loading firmware over USB

USB does not power the board: connect the battery or a power supply too.

1. Take everything out of the expansion socket J28. The bootloader also listens on PB10, PB11 and PC11.
2. Hold BOOT, press and release RESET, release BOOT.
3. Load the firmware with STM32CubeProgrammer (connection type UART), or with `stm32flash`:

   ```sh
   stm32flash -w firmware.bin -v /dev/ttyUSB0
   ```

4. Press RESET to start the program.

Debugging needs ST-Link on J26.

## USB on Linux

The CH340 driver is part of the Linux kernel; the port appears as `/dev/ttyUSB0`. If the port disappears
at once on Ubuntu 22.04, the braille display service `brltty` has taken it. If you do not use a braille
display, remove it:

```sh
sudo apt remove brltty
```
