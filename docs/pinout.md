# KPI Rover Chassis Controller (ECU) Pinout

Signal assignment of board version 2.1, taken from the KiCad project. The full STM32CubeMX pin
configuration is in [mcu_pinout.ioc](mcu_pinout.ioc). Connector pinouts are in
[requirements.md](requirements.md).

## Microcontroller

| Function | Peripheral | Pins |
| --- | --- | --- |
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
| Servo 1–6 (J18, J19, J20, J22, J23, J24) | GPIO, open drain only | PD0, PD1, PD2, PD3, PD4, PD7 |
| Current of all servos | ADC, channel 9 | PB1 |
| Current of servo 6 (J24, gripper) | ADC, channel 5 | PA5 |
| External LEDs (J2) | GPIO, high = on | PE2 — red, PE3 — yellow, PE4 — green |
| Buzzer | GPIO, high = on | PE7 |
| Supply voltage | ADC, channel 11 | PC1 |
| Blue status LEDs 1–4 (D1, D4, D5, D6) | GPIO, active low | PB12, PB13, PB14, PB15 |
| Servo power | GPIO, high = on | PD8 |
| DIP switch 1–4 (U3) | GPIO, ON = low | PE12, PE13, PE14, PE15 |
| SWD (J26) | — | PA13 — SWDIO, PA14 — SWCLK, PB3 — SWO |
| Crystal | HSE | PH0, PH1 |

Encoder 2 must use TIM5, because TIM2 drives motors 2 and 4. Servo pins must stay open drain: they are
pulled up to 5 V on the board.
