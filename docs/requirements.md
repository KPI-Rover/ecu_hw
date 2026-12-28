# KPI Rover Chassis Controller (ECU) Requirements

Requirements for board version 2.1 on the STM32F407VGT6 microcontroller. The first version, an
expansion board for the STM32F407G-DISC1 development board, is in the `disco-main` branch.

A few requirements were changed during the board design; these changes are marked
**Implementation 2.0** or **Implementation 2.1** in the text. The microcontroller pin assignment is in
[pinout.md](pinout.md).

## General requirements

#### REQ.1 Power

1. The controller must be powered by an external source with a voltage of 6 V to 18 V
   (2S to 4S lithium battery).
2. The controller must have reverse polarity protection.
3. Screw terminals must be used for power connections.

#### REQ.4 Input voltage measurement

The microcontroller must measure the input voltage.

Implementation: `MCU`: `POWER_SUPPLY_ADC`.

#### REQ.5 Motor control

The controller must drive 4 DC motors directly, in both directions, with PWM up to 20 kHz. The motor
drivers are on the board and powered from the battery. The microcontroller must measure the current of
each motor.
Connector type: `JST PH`. Pinout:

1. Motor output `A`.
2. Motor output `B`.

Implementation: `DRV8251A`; `MCU`: `MOTORx_IN1`, `MOTORx_IN2`, `IPROPIx`. The current limit is about 1.9 A.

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

Implementation: `MCU`: `LED_RED`, `LED_YELLOW`, `LED_GREEN`.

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

The controller must have 6 servo connectors for small servos.
Connector type: 2.54 mm pin header. Pinout:

1. `GND`.
2. `+5V`.
3. `PWM`.

**Implementation 2.1:** three 6-pin headers side by side, one for each signal, so each row can have its own
colour: J20 `GND` blue, J19 `+5V` red, J18 `PWM` yellow. Each servo uses one pin of each header.

Implementation: `MCU`: `SERVOx_PWM`, open drain with a pull-up to 5 V. All servos share a 3 A resettable
fuse.

The microcontroller must measure the total current of all servos and, separately, the current of servo 6.
Connect the gripper to servo 6.

Implementation: `INA180A1`; `MCU`: `SERVO_I`, `SERVO6_I`.

| Signal | Shunt | Scale | Range |
| --- | --- | --- | --- |
| `SERVO_I`, all servos | R92, 20 mΩ | 0.4 V/A | about 8 A |
| `SERVO6_I`, servo 6 | R93, 100 mΩ | 2 V/A | about 1.6 A |

Both signals have a 72 Hz low-pass filter. The total includes the current of servo 6.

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

Implementation: `MCU`: `BUZZER_OUT`.

**Implementation 2.1:** a magnetic buzzer without a generator, so the firmware can play different tones. The
firmware must drive it with a square wave and must not keep the output high.

#### REQ.17 Onboard status LEDs

The controller must have 4 onboard blue status LEDs controlled by the microcontroller. The current
through each LED must be limited to 5 mA.

Implementation: `MCU`: `STATUS_LED_x`.

#### REQ.18 IMU

The controller must have an onboard `ICM-42670-P` (IMU) connected to the microcontroller.

Implementation: `MCU`: `IMU_I2C_SCL`, `IMU_I2C_SDA`, `IMU_INT1`.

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

**Implementation 2.1:** the firmware can also be loaded over USB, see REQ.24.

#### REQ.22 +5 V power output

The controller must have a connector to power external devices from +5 V.
Connector type: `JST PH`. Pinout:

1. `+5V`.
2. `GND`.

**Implementation 2.1:** a 2 A resettable fuse protects this output.

#### REQ.23 +3.3 V power output

The controller must have a connector to power external devices from +3.3 V.
Connector type: `JST PH`. Pinout:

1. `+3.3V`.
2. `GND`.

**Implementation 2.1:** connectors `J4`, `J21` and `J28` together can take up to 0.3 A from +3.3 V. Above this
the 3.3 V regulator `U2` can overheat. The limit is calculated for 40 °C around the board, not measured.

#### REQ.24 USB serial port

The controller must have a USB-C connector for a serial connection to a computer and for loading
firmware through the bootloader of the microcontroller.

Implementation: `CH340N`, `USBLC6-2SC6`; `MCU`: `USART1_TX`, `USART1_RX`. The board is not powered from
USB. The connector is SMD and is on the bottom side.

#### REQ.25 Expansion socket

The controller must have a female socket with free microcontroller pins, `+3.3V`, `+5V` and `GND`, with the
pin names on the board.
Connector type: 2.54 mm female header, 2×5. Pinout: [pinout.md](pinout.md#expansion-socket-j28).

#### REQ.26 Buttons

The controller must have a RESET button and a BOOT button.

#### REQ.27 First power-up

It must be possible to power the 5 V regulator, the 3.3 V regulator and the microcontroller one after
another.

Implementation: 0 Ω links `R47` (input of the 3.3 V regulator) and `R96` (output of the 3.3 V regulator). The
factory solders them; remove both before the first power-up. The order is in [first_power_up.md](first_power_up.md).

#### REQ.28 Ground loops

The controller must have two GND loops for oscilloscope probes: one near the 3.3 V and 5 V outputs and
one near the motor drivers.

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
- the 4 status LEDs and the power LED;
- the DIP switch;
- the RESET and BOOT buttons;
- the buzzer, if it is SMD.

The expansion socket and the GND loops are through-hole parts on the top side.

All connectors must be on the top side.

**Implementation 2.1:** the USB-C connector is on the bottom side, at the board edge.

#### REQ.204 Design tool

The board must be designed in [KiCad EDA](https://www.kicad.org/).

#### REQ.205 Schematic

The schematic must be a multi-page KiCad document with A4 or A3 pages.

**Implementation 2.1:** nine A4 pages: a block diagram and eight pages for the parts of the board.

#### REQ.206 Component ordering

All components must be available from [LCSC](https://www.lcsc.com/). Each component in the KiCad
schematic must have an `LCSC Part` field.
