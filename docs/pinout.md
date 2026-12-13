# KPI Rover Chassis Controller (ECU) Pinout

Signal assignment of board version 2.0, taken from the KiCad project. The full STM32CubeMX pin
configuration is in [mcu_pinout.ioc](mcu_pinout.ioc). Connector pinouts are in
[requirements.md](requirements.md).

## Microcontroller

| Function | Peripheral | Pins |
| --- | --- | --- |
| UART J5 | USART2 | PD5 — TX, PD6 — RX |
| UART J6 | USART3 | PC10 — TX, PD9 — RX |
| PCA9685 U5, U6 | I2C2 | PB10 — SCL, PB11 — SDA |
| IMU MPU-6050 | I2C1 | PB6 — SCL, PB7 — SDA |
| External I2C J21 | I2C3 | PA8 — SCL, PC9 — SDA |
| CAN J25 | CAN1 | PA12 — TX, PA11 — RX |
| Encoder 1 (J7) | TIM1 | PE9 — A, PE11 — B |
| Encoder 2 (J8) | TIM2 | PA0 — A, PA1 — B |
| Encoder 3 (J9) | TIM3 | PA6 — A, PA7 — B |
| Encoder 4 (J10) | TIM4 | PD12 — A, PD13 — B |
| Ultrasonic sensor 1 (J14) | — | PC2 — TRIG, PB8 — ECHO |
| Ultrasonic sensor 2 (J15) | — | PC3 — TRIG, PB9 — ECHO |
| Supply voltage | ADC, channel 11 | PC1 |
| Blue status LEDs 1–4 (D1, D4, D5, D6) | GPIO, active low | PB12, PB13, PB14, PB15 |
| Servo power | GPIO, high = on | PD8 |
| DIP switch 1–4 (U3) | GPIO, ON = low | PE12, PE13, PE14, PE15 |
| SWD (J26) | — | PA13 — SWDIO, PA14 — SWCLK, PB3 — SWO |
| Crystal | HSE | PH0, PH1 |

## PCA9685

Both chips are on the I2C2 bus.

| Channel | U5, address 0x41 | U6, address 0x42 |
| --- | --- | --- |
| 0 | External LED R (J2) | Servo 1 (J18) |
| 1 | External LED Y (J2) | Servo 2 (J19) |
| 2 | External LED G (J2) | Servo 3 (J20) |
| 3 | Buzzer | Servo 4 (J22) |
| 4 | Motor 1 — PWM (J12) | Servo 5 (J23) |
| 5 | Motor 1 — F (J12) | Servo 6 (J24) |
| 6 | Motor 1 — R (J12) | — |
| 7 | Motor 2 — PWM (J13) | — |
| 8 | Motor 2 — F (J13) | — |
| 9 | Motor 2 — R (J13) | — |
| 10 | Motor 3 — PWM (J16) | — |
| 11 | Motor 3 — F (J16) | — |
| 12 | Motor 3 — R (J16) | — |
| 13 | Motor 4 — PWM (J17) | — |
| 14 | Motor 4 — F (J17) | — |
| 15 | Motor 4 — R (J17) | — |
