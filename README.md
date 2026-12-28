# KPI Rover Chassis Controller PCB

Chassis controller (ECU) board of the [KPI Rover](https://kpi-rover.github.io/) on the STM32F407VGT6,
version 2.1. The website describes the board for users:
[Chassis Controller](https://kpi-rover.github.io/en/docs/platform/ecu).

Version 2.1 has not been built or tested yet.

## Download

Every [release](https://github.com/KPI-Rover/ecu_hw/releases) has one archive, `ecu_hw-vX.Y.zip`, with
everything: the KiCad project, files for ordering at JLCPCB, the schematic in PDF, a 3D model and the
list of parts.

## Folders

| Folder | Contents |
| --- | --- |
| [kicad](kicad) | KiCad 10 project, open `chassis_controller.kicad_pro` |
| [docs](docs) | [Requirements](docs/requirements.md), [pinout](docs/pinout.md), [STM32CubeMX pin file](docs/mcu_pinout.ioc), [first power-up and USB](docs/first_power_up.md) |
| [bringup](bringup) | Test firmware for checking a board |
| [tools](tools) | Script that makes the files for ordering and for a release |

Changes between versions are in [CHANGELOG.md](CHANGELOG.md).

## Making a release

1. Set `BOARD_VERSION` in KiCad (Board Setup, Text Variables). The board, the schematic and the file
   names take the version from there. Describe the changes in `CHANGELOG.md` and commit.
2. Run `tools/make_production.py --stock`. It stops if ERC or DRC finds a problem, and checks LCSC
   stock for 5 boards. The files appear in `production/`, which is not stored in git.
3. Upload the files from `production/ecu_hw-vX.Y/order` to JLCPCB and check the placement preview.
   To solder the board yourself, order only the boards and a stencil for the bottom side, and buy the parts
   from `all-parts.csv` at LCSC.
4. Publish a GitHub release with the tag `vX.Y` and attach the archive from `production/`.

In Claude Code, `/board-release` does these steps and asks before it publishes anything.

## Branches

- `stm32-main` — boards on the STM32F407VGT6, version 2.0 and later
- `disco-main` — version 1.0, an expansion board for the STM32F407G-DISC1
