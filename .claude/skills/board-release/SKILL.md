---
name: board-release
description: Prepare the chassis controller board for production. Checks the KiCad project, makes the Gerber, BOM and placement files for JLCPCB, and drafts a GitHub release with one archive. Use when asked to order the board, make production files, or release a board version.
---

# Board release

`tools/make_production.py` does the work; `python3 tools/make_production.py --help` lists its options. Your
part is to check what a script cannot, and to ask before anything leaves this computer.

## 1. Prepare

- KiCad must be closed: look for `kicad/~*.lck`. Never edit a file that is open in KiCad.
- Read `BOARD_VERSION` in `kicad/chassis_controller.kicad_pro`. A version that was already ordered or
  tagged must not be reused; ask the user for the next one.
- `CHANGELOG.md` must describe this version. Compare it with `git log` since the last tag. State what has
  not been built or tested.
- Check that `docs/pinout.md`, `docs/requirements.md` and `docs/mcu_pinout.ioc` match the schematic if
  pins or connectors changed.
- Commit only when the user agrees.

## 2. Make the files

Ask how many boards to order if you do not know, then run:

    tools/make_production.py --stock --boards <boards>

For a trial from uncommitted files add `--draft`. Do not order from draft files.

- If ERC or DRC stops the script, fix the cause on the board, warnings too. Do not lower the severity in
  KiCad or add exclusions just to get through.
- For each part with low stock, propose a replacement with the same value, package and rating. Prefer
  JLCPCB Basic, then Preferred parts. Change it in the schematic and on the board together.

## 3. Look at the result

- Open `board-top.png` and `board-bottom.png`: version text, logo, connectors on top, no missing part.
- Compare the number of factory and hand-soldered parts with the previous version and explain a difference.
- New package in the BOM: add its angle to `tools/jlc_rotation.csv` with the note `not verified` until it has
  been checked in the JLCPCB preview. JLCPCB may draw one part differently from others in the same package;
  then add a row with its LCSC number above the package row.

## 4. Ordering

Ask whether the factory places the SMD parts or the user solders the whole board.

**Soldering by hand.** Board 2.0 was made this way. The user orders the boards and a stencil for the bottom
side from the gerber zip, and the parts from `all-parts.csv` at LCSC. The quantities include spares; LCSC
sells small parts in packs, so its cart rounds them up. LCSC and JLCPCB have separate stock.

**Factory assembly at JLCPCB.**

The user uploads the files from `production/ecu_hw-v<version>/order` and pays; do not order, log in or
accept terms for them. Give them this list:

- 2 layers, 1.6 mm, PCB Assembly, Standard type (U7 is not available in Economic), assembly side Bottom.
- In the placement preview, check pin 1 and the diode direction of the parts the script printed, against
  `board-bottom.png`.
- If a part is turned in the preview, correct `tools/jlc_rotation.csv`, remove `not verified`, and run the
  script again, so the next order is right.

## 5. GitHub release

Show the release notes and the list of files, and ask for permission to push and to create the draft.
After a clear yes:

    git push
    gh release create v<version> --draft --target <pushed commit> --title "Chassis controller <version>" \
      --notes-file <notes> production/ecu_hw-v<version>.zip production/ecu_hw-v<version>/order/*

The release files must come from the commit in `--target`, without `--draft` in the script. A draft is
visible only to people who can write to the repository. The user publishes it, which also creates the tag.

`Source code (zip)` that GitHub adds has no order files, so the notes must name `ecu_hw-v<version>.zip` as
the file to download.

Afterwards remind the user about the links to this repository on the website, `docs/platform/ecu.md` in
KPI-Rover.github.io, if files moved or the described version changed.
