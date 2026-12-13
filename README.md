# KPI Rover Chassis Controller PCB

Chassis controller (ECU) board of the [KPI Rover](https://kpi-rover.github.io/) on the STM32F407VGT6,
version 2.0. The board description for users is on the website:
[Chassis Controller](https://kpi-rover.github.io/en/docs/platform/ecu/overview).

## Documents

- [Requirements](docs/requirements.md)
- [Pinout](docs/pinout.md): microcontroller pins and PCA9685 channels
- [mcu_pinout.ioc](docs/mcu_pinout.ioc): STM32CubeMX pin configuration

## Files

- KiCad project: `chassis_controller.kicad_sch`, `chassis_controller.kicad_pcb`
- [fabrication](fabrication): Gerber archive and bill of materials with LCSC codes

## Branches

- `stm32-main` — version 2.0 on the STM32F407VGT6 (this branch)
- `disco-main` — version 1.0, an expansion board for the STM32F407G-DISC1
