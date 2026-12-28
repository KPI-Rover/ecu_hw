# KPI Rover Chassis Controller (ECU) Pinout

Signal assignment of board version 2.1, taken from the KiCad project. The full STM32CubeMX pin
configuration is in [mcu_pinout.ioc](mcu_pinout.ioc). Connector pinouts are in
[requirements.md](requirements.md).

## Microcontroller

| Function | Peripheral | Pins |
| --- | --- | --- |
| USB-C (J27), through the CH340N U15 | USART1 | PA9 — TX, PA10 — RX |
| UART J5 | USART2 | PD5 — TX, PD6 — RX |
| UART J6 | USART3 | PC10 — TX, PD9 — RX |
| IMU ICM-42670-P (U7) | I2C1 | PB6 — SCL, PB7 — SDA, PE1 — INT1 |
| External I2C J21 | I2C3 | PA8 — SCL, PC9 — SDA |
| CAN J25 | CAN1 | PA12 — TX, PA11 — RX |
| Encoder 1 (J7) | TIM1 | PE9 — A, PE11 — B |
| Encoder 2 (J8) | TIM5 | PA0 — A, PA1 — B |
| Encoder 3 (J9) | TIM3 | PA6 — A, PA7 — B |
| Encoder 4 (J10) | TIM4 | PD12 — A, PD13 — B |
| Ultrasonic sensor 1 (J14) | TIM10 CH1 | PC2 — TRIG, PB8 — ECHO |
| Ultrasonic sensor 2 (J15) | TIM11 CH1 | PC3 — TRIG, PB9 — ECHO |
| Motor 1 (J12) | TIM8 CH1, CH2 | PC6 — IN1, PC7 — IN2 |
| Motor 2 (J13) | TIM8 CH3, TIM2 CH1 | PC8 — IN1, PA15 — IN2 |
| Motor 3 (J16) | TIM9 CH1, CH2 | PE5 — IN1, PE6 — IN2 |
| Motor 4 (J17) | TIM2 CH3, CH4 | PA2 — IN1, PA3 — IN2 |
| Motor current 1–4 | ADC, channels 4, 14, 15, 8 | PA4, PC4, PC5, PB0 |
| Servo 1–6 (pins 1–6 of J18) | GPIO, open drain only | PD0, PD1, PD2, PD3, PD4, PD7 |
| Current of all servos | ADC, channel 9 | PB1 |
| Current of servo 6 (gripper) | ADC, channel 5 | PA5 |
| External LEDs (J2) | GPIO, high = on | PE2 — red, PE3 — yellow, PE4 — green |
| Buzzer | GPIO, square wave | PE7 |
| Supply voltage | ADC, channel 11 | PC1 |
| Blue status LEDs 1–4 (D1, D4, D5, D6) | GPIO, active low | PB12, PB13, PB14, PB15 |
| Servo power | GPIO, high = on | PD8 |
| DIP switch 1–4 (U3) | GPIO, ON = low | PE12, PE13, PE14, PE15 |
| SWD (J26) | — | PA13 — SWDIO, PA14 — SWCLK, PB3 — SWO |
| Expansion socket (J28) | see below | PB10, PB11, PC11, PC12, PD14, PD15 |
| BOOT button (SW2) | — | BOOT0 |
| RESET button (SW1) | — | NRST |
| BOOT1, connected to GND | — | PB2 |
| Crystal | HSE | PH0, PH1 |

Encoder 2 must use TIM5, because TIM2 drives motors 2 and 4. Servo pins must stay open drain: they are
pulled up to 5 V on the board.

The servo headers are three rows of six pins: J18 is PWM, J19 is +5 V, J20 is GND. Pin 1 of each row is
servo 1.

The buzzer has no generator. Toggle PE7 from the interrupt of a free timer, for example TIM6, at twice the
tone frequency. It is loudest at about 2.7 kHz. Set PE7 low when there is no sound: a constant high level
overheats the buzzer.

PB2 is connected directly to GND. Never configure it as an output.

## Expansion socket J28

A 2×5 female socket with 2.54 mm pitch. Pin 1 is GND. The names are printed next to the pins.

| Pin | Signal | Can be used as |
| --- | --- | --- |
| 1 | GND | |
| 2 | +3.3 V | up to 0.3 A together with J4 and J21 |
| 3 | PB10 | I2C2 SCL, USART3 TX, SPI2 SCK, TIM2 CH3 |
| 4 | PB11 | I2C2 SDA, USART3 RX, TIM2 CH4 |
| 5 | PC12 | UART5 TX, SPI3 MOSI; 10 kΩ pull-up to 3.3 V, for a one-wire serial servo bus |
| 6 | PC11 | UART4 RX, SPI3 MISO |
| 7 | PD14 | GPIO; TIM4 CH3 |
| 8 | PD15 | GPIO; TIM4 CH4 |
| 9 | +5 V | shares the 2 A fuse with J3 |
| 10 | GND | |

- Each signal has a 100 Ω series resistor. Signals are 3.3 V.
- Some timers and UARTs are already used on the board: TIM2 drives motors 2 and 4, TIM4 reads encoder 4,
  USART3 is on J6.
