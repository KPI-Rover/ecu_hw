# Changelog

## 2.1 — not released

Not built or tested yet.

- Four DRV8251A motor drivers on the board, powered from the battery, with a current limit of about 1.9 A
  and current measurement. Motors connect directly to 2-pin JST PH connectors.
- Motor PWM comes from STM32 timers and can run at 20 kHz. Servos, external LEDs and the buzzer are also
  driven by the STM32. Both PCA9685 chips are removed.
- ICM-42670-P replaces the MPU-6050, which is no longer produced. The firmware needs a new driver.
- Input voltage is 6–18 V (2S–4S battery), with reverse polarity and surge protection.
- Fixed: the tab of the 3.3 V regulator U2 was connected to GND instead of 3.3 V.
- Servo connectors are three 6-pin 2.54 mm headers, one row each for PWM, +5 V and GND.
- Current measurement for all servos together and for servo 6 (gripper) separately.
- USB-C connector with a CH340N for a serial port and for loading firmware. The board is not powered from
  USB.
- A smaller magnetic buzzer without a generator, for different tones. The firmware must drive it with a
  square wave.
- RESET and BOOT buttons near the USB-C connector. PB2 (BOOT1) is connected to GND.
- Expansion socket J28 with six free microcontroller pins, 3.3 V and 5 V.
- Two GND loops for oscilloscope probes.
- 0 Ω links for the first power-up: only R47 before the 3.3 V regulator and the new R96 after it. The
  factory solders them; remove both before the first power-up. R46, R48, R49 and R51 are removed.
- The 5 V output J3 is JST PH instead of a screw terminal, with a 2 A resettable fuse.
- All SMD parts are on the bottom side, except the LEDs at the board edge, the DIP
  switch and the buttons.
- Fixed after a review: wide copper from VM to the input of the 5 V converter U1 and to C49, and a ground
  path from the output capacitors back to U1. C83 (100 nF) is next to the U1 input.
- The compensation of U1 (R15, C8, C9) matches the 2 × 1000 µF output capacitors.
- C84–C87 (10 µF) at the motor drivers and a low-ESR C50 slow down the voltage rise when a 4S battery is
  connected.
- R101 is 4.7 kΩ, so the microcontroller feeds less current into the USB chip when USB is not connected.
- The solder paste opening under U1 is split into four, so a board can be made by hand with a stencil.
- The KiCad project moved to `kicad/`.
- The schematic is split into A4 pages: a block diagram on page 1, then one page for each part of the board. The
  connections did not change.
- Straighter tracks: detours left after parts had moved are removed, and the 5V_OUT track is 0.8 mm wide all the way.
- Ground tracks inside the ground pour are removed (211 of 217), +3.3V has one trunk width of 0.5 mm (0.4 mm only
  between the J28 pins), pin 11 of U4 is joined directly to capacitor C22.
- The power input J1 is a blue KF301-5.0-2P screw terminal (17 A) instead of DB127V-5.08-2P (12 A).
- More copper for cooling the 3.3 V regulator U2: 1.8 cm² on both sides instead of 0.2 cm². The +3.3 V outputs J4,
  J21 and J28 together can take up to 0.3 A.
- The tracks of status LEDs 1 and 2 no longer run next to the switching node of the 5 V converter.
- The resistors of the status LEDs are 470 Ω instead of 360 Ω, so the current stays below 5 mA.

## 2.0.1 — 2026-12-28

The last state of board 2.0, with the servo power fix that is missing from the tag `v2.0`. The board still has
the U2 fault described under 2.1, so do not order new boards from it.

## 2.0 — 2026-04-06

First version on the STM32F407VGT6. The tag `v2.0` and the Gerber files in it do not contain the servo
power fix made later the same day (commit `ee1c14d`).

## 1.0 — 2026-01-18

Expansion board for the STM32F407G-DISC1, branch `disco-main`.
