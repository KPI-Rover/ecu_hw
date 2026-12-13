# KPI Rover Chassis Controller (ECU) Requirements

Requirements for board version 2.0 on the STM32F407VGT6 microcontroller. The first version, an
expansion board for the STM32F407G-DISC1 development board, is in the `disco-main` branch.

A few requirements were changed during the board design; these changes are marked
**Implementation 2.0** in the text. The microcontroller pin and PCA9685 channel assignment is in
[pinout.md](pinout.md).

## General requirements

#### REQ.1 Power

1. The controller must be powered by an external source with a voltage of 6 V to 30 V.
2. The controller must have reverse polarity protection.
3. Screw terminals must be used for power connections.

#### REQ.4 Input voltage measurement

The microcontroller must measure the input voltage.

Implementation: `MCU`: `POWER_SUPPLY_ADC`.

#### REQ.5 Motor control

The controller must have 4 groups of output signals for motor control.
Connector type: `JST PH`. Pinout:

1. `PWM` — PWM up to 20 kHz, 5 V logic level.
2. `Forward` (F) — direction control output, 5 V logic level.
3. `Reverse` (R) — direction control output, 5 V logic level.
4. `GND`.

Implementation: `PCA9685PW`.

#### REQ.6 Encoders

The controller must have 4 groups of encoder inputs.
Connector type: `JST PH`. Pinout:

1. `+3.3V` — encoder power.
2. `GND`.
3. `Phase A`.
4. `Phase B`.

Implementation: `MCU`: `ENCx_A`, `ENCx_B`.

#### REQ.7 External status LEDs

The controller must have an output for 3 external status LEDs: red, yellow and green.
The current through each LED must be limited to 15 mA.
Connector type: `JST PH`. Pinout:

1. `GND`.
2. `R` — red.
3. `Y` — yellow.
4. `G` — green.

Implementation: `PCA9685PW`.

**Implementation 2.0:** the current is limited to 10 mA, the most a PCA9685PW output allows.

#### REQ.8 Ultrasonic sensors

The controller must have 2 inputs for HC-SR04 ultrasonic sensors.
Connector type: `JST PH`. Pinout:

1. `+5V`.
2. `GND`.
3. `TRIG`.
4. `ECHO`.

Implementation: `MCU`: `USSx_TRIG`, `USSx_ECHO`. The `ECHO` signal is 5 V, so on the board it goes
through a voltage divider.

#### REQ.9 Serial interfaces

The controller must have 2 serial interface connectors at TTL level (3.3 V).
Connector type: `JST PH`. Pinout:

1. `GND`.
2. `TX`.
3. `RX`.

Implementation: `MCU`: `USARTx_TX`, `USARTx_RX`.

#### REQ.10 External I2C interface

The controller must have a connector for external I2C devices.
Connector type: `JST PH`. Pinout:

1. `SDA`.
2. `SCL`.
3. `3.3V`.
4. `GND`.

Implementation: `MCU`: `EXT_I2C_SCL`, `EXT_I2C_SDA`.

#### REQ.11 Servos

The controller must have 6 servo connectors.
Connector type: `JST PH`. Pinout:

1. `+5V`.
2. `PWM`.
3. `GND`.

Implementation: all `PWM` signals are connected to the `PCA9685PW`.

#### REQ.12 Servo power switching

The microcontroller must switch the power of all servos on and off.

Implementation: `MCU`: `SERVO_PWR`.

#### REQ.13 CAN interface

The controller must have a CAN connector with an `SN65HVD230` driver. A termination resistor
between CAN High and CAN Low must be switched on and off by a jumper.
Connector type: `JST PH`. Pinout:

1. `GND`.
2. `CAN High`.
3. `CAN Low`.

Implementation: `MCU`: `CAN1_TX`, `CAN1_RX`.

**Implementation 2.0:** the jumper is a solder jumper (JP1), open by default.

#### REQ.16 Buzzer

The controller must have an onboard buzzer controlled by the microcontroller.

Implementation: `PCA9685PW`.

#### REQ.17 Onboard status LEDs

The controller must have 4 onboard blue status LEDs controlled by the microcontroller. The current
through each LED must be limited to 5 mA.

Implementation: `MCU`: `STATUS_LED_x`.

#### REQ.18 IMU

The controller must have an onboard `MPU-6050` (IMU) connected to the microcontroller.

Implementation: `MCU`: `IMU_I2C_SCL`, `IMU_I2C_SDA`.

#### REQ.19 DIP switch

The controller must have an onboard 4-position DIP switch connected to the microcontroller.

Implementation: `MCU`: `DIPx`.

#### REQ.20 Microcontroller

The controller must be built on the STM32F407VGTx microcontroller.

#### REQ.21 Flashing connector

The controller must have an onboard connector for flashing the microcontroller.
Connector type: `JST PH`. Pinout:

1. `+3.3V`.
2. `SWCLK`.
3. `GND`.
4. `SWDIO`.
5. `NRST`.
6. `SWO`.

#### REQ.22 +5 V power output

The controller must have a connector to power external devices from +5 V.
Connector type: `JST PH`. Pinout:

1. `+5V`.
2. `GND`.

**Implementation 2.0:** a screw terminal J3 is used instead of JST PH, because this output can carry
a high current.

#### REQ.23 +3.3 V power output

The controller must have a connector to power external devices from +3.3 V.
Connector type: `JST PH`. Pinout:

1. `+3.3V`.
2. `GND`.

## Mechanical requirements

#### REQ.200 Dimensions

The board must not exceed 100×100 mm.

**Implementation 2.0:** 100×75 mm.

#### REQ.201 Layers

The board must have 2 layers. All free areas on both layers must be filled with ground (GND).

#### REQ.202 Mounting

The board must have 4 holes of 3.2 mm diameter in the corners for mounting to the chassis.

#### REQ.203 Component placement

All SMD components must be on the bottom side, except:

- SMD connectors;
- the 4 status LEDs;
- the buzzer, if it is SMD.

All connectors must be on the top side.

#### REQ.204 Design tool

The board must be designed in [KiCad EDA](https://www.kicad.org/).

#### REQ.205 Schematic

The schematic must be a multi-page KiCad document with A3 pages.

**Implementation 2.0:** the schematic is a single A3 sheet.

#### REQ.206 Component ordering

All components must be available from [LCSC](https://www.lcsc.com/). Each component in the KiCad
schematic must have an `LCSC Part` field.
