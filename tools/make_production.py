#!/usr/bin/env python3
"""Check the board and make all files for ordering and for a GitHub release.

    tools/make_production.py             release files, needs a clean git tree
    tools/make_production.py --draft     same from uncommitted files
    tools/make_production.py --stock 5   also check LCSC stock for 5 boards

The result is in production/. The board version comes from the BOARD_VERSION
text variable of the KiCad project (File > Board Setup > Text Variables).
Needs KiCad 10 with its Python module, and git.
"""
import argparse
import csv
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pcbnew

ROOT = Path(__file__).resolve().parent.parent
PROJECT = ROOT / "kicad" / "chassis_controller.kicad_pro"
PCB = PROJECT.with_suffix(".kicad_pcb")
SCH = PROJECT.with_suffix(".kicad_sch")
ROTATIONS = ROOT / "tools" / "jlc_rotation.csv"
OUT = ROOT / "production"
NAME = "ecu_hw"

# The factory places SMD parts on this side only; the rest is soldered by hand.
FACTORY_SIDE = "bottom"
GERBER_LAYERS = ("F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,"
                 "F.Mask,B.Mask,Edge.Cuts")
# Outlines printed over each other or cut by the solder mask do no harm.
ALLOWED_DRC = {"silk_overlap", "silk_over_copper"}
STOCK_URL = "https://jlcsearch.tscircuit.com/api/search?limit=5&q="


def run(*cmd):
    r = subprocess.run([str(c) for c in cmd], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"Failed: {' '.join(map(str, cmd))}\n{r.stdout}{r.stderr}")
    return r.stdout.strip()


def check_git(version):
    dirty = run("git", "status", "--porcelain")
    if dirty:
        sys.exit("Commit these changes first, or use --draft:\n" + dirty)
    tag = subprocess.run(["git", "rev-parse", "-q", "--verify", f"refs/tags/v{version}^{{commit}}"],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    if tag and tag != run("git", "rev-parse", "HEAD"):
        sys.exit(f"Tag v{version} already exists on another commit. "
                 "Raise BOARD_VERSION in the KiCad project.")


def check_rules(tmp):
    """ERC must be clean; DRC may only have the harmless silkscreen warnings."""
    erc, drc = tmp / "erc.json", tmp / "drc.json"
    with ThreadPoolExecutor() as pool:
        list(pool.map(lambda c: run(*c), [
            ("kicad-cli", "sch", "erc", "--severity-all", "--format", "json", "-o", erc, SCH),
            ("kicad-cli", "pcb", "drc", "--severity-all", "--schematic-parity", "--refill-zones",
             "--format", "json", "-o", drc, PCB)]))
    found = [v for s in json.loads(erc.read_text())["sheets"] for v in s["violations"]]
    d = json.loads(drc.read_text())
    found += [v for v in d["violations"]
              if v["severity"] == "error" or v["type"] not in ALLOWED_DRC]
    found += d["unconnected_items"] + d["schematic_parity"]
    if found:
        lines = [f"  {v['severity']}: {v['description']}: "
                 + "; ".join(i["description"] for i in v["items"]) for v in found[:30]]
        sys.exit(f"ERC and DRC found {len(found)} problems:\n" + "\n".join(lines))
    harmless = len(d["violations"])
    print(f"ERC: clean. DRC: clean, {harmless} harmless silkscreen warnings.")


def read_parts():
    mm = pcbnew.ToMM
    parts = []
    for f in pcbnew.LoadBoard(str(PCB)).GetFootprints():
        if f.IsExcludedFromBOM() or f.IsDNP():
            continue
        # middle of the pads: some KiCad footprints have their origin elsewhere
        box = None
        for pad in f.Pads():
            if box is None:
                box = pad.GetBoundingBox()
            else:
                box.Merge(pad.GetBoundingBox())
        side = "bottom" if f.IsFlipped() else "top"
        smd = bool(f.GetAttributes() & pcbnew.FP_SMD)
        parts.append(dict(
            ref=f.GetReference(), value=f.GetValue(),
            lcsc=f.GetFieldText("LCSC Part") if f.HasField("LCSC Part") else "",
            footprint=str(f.GetFPID().GetLibItemName()), side=side,
            factory=smd and side == FACTORY_SIDE,
            x=mm(box.GetCenter().x), y=-mm(box.GetCenter().y),
            angle=f.GetOrientationDegrees()))
    parts.sort(key=lambda p: natural(p["ref"]))
    missing = [p["ref"] for p in parts if not re.fullmatch(r"C\d+", p["lcsc"])]
    if missing:
        sys.exit("No LCSC part number: " + ", ".join(missing))
    return parts


def natural(ref):
    return [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", ref)]


def jlc_angle(part, rules):
    """JLCPCB draws some packages at another angle and mirrors the bottom side."""
    angle = 180 - part["angle"] if part["side"] == "bottom" else part["angle"]
    for r in rules:
        if re.search(r["footprint"], part["footprint"]):
            return (angle + float(r["rotation"])) % 360
    return angle % 360


def group(parts):
    rows = {}
    for p in parts:
        rows.setdefault((p["lcsc"], p["value"], p["footprint"]), []).append(p["ref"])
    return [(value, ",".join(refs), footprint, lcsc, len(refs))
            for (lcsc, value, footprint), refs in rows.items()]


def write_csv(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def check_stock(parts, boards):
    need = Counter()
    for p in parts:
        need[p["lcsc"]] += boards
    refs = {p["lcsc"]: p for p in reversed(parts)}

    def look(lcsc):
        req = urllib.request.Request(STOCK_URL + lcsc, headers={"User-Agent": "Mozilla/5.0"})
        for _ in range(3):
            try:
                with urllib.request.urlopen(req, timeout=12) as r:
                    for c in json.load(r)["components"]:
                        if c["lcsc"] == int(lcsc[1:]):
                            return c["stock"]
                return None
            except OSError:
                continue
        return None

    with ThreadPoolExecutor(6) as pool:
        stock = dict(zip(need, pool.map(look, need)))
    low = 0
    for lcsc, n in need.items():
        s = stock[lcsc]
        # keep a margin: the stock changes until the order is paid
        if s is None or s < max(3 * n, 100):
            low += 1
            who = "factory" if refs[lcsc]["factory"] else "by hand"
            print(f"  STOCK {lcsc} {refs[lcsc]['ref']} {refs[lcsc]['value']} ({who}): "
                  f"need {n}, in stock {'unknown' if s is None else s}")
    print(f"Stock for {boards} boards: {len(need)} part numbers, {low} need attention.")


ORDER = """KPI Rover chassis controller (ECU), version {version}

order/     files for JLCPCB
           {base}-gerber.zip  board
           {base}-bom.csv     parts the factory places
           {base}-cpl.csv     their positions
hand-soldering.csv            parts to solder yourself
schematic.pdf, board-top.png, board-bottom.png, board.step
source/    the repository at this version, open source/kicad in KiCad 10

Order at JLCPCB: 2 layers, 1.6 mm, PCB Assembly, Standard type (U7 needs it),
assembly side Bottom. The factory places {factory} parts, {hand} are left for you.
Before paying, check these parts in the placement preview against
board-bottom.png, pin 1 and the direction of diodes: {polar}.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--draft", action="store_true", help="allow uncommitted changes")
    ap.add_argument("--stock", type=int, metavar="BOARDS", help="check LCSC stock")
    args = ap.parse_args()

    version = json.loads(PROJECT.read_text())["text_variables"]["BOARD_VERSION"]
    if not args.draft:
        check_git(version)
    base = f"{NAME}-v{version}" + ("-draft" if args.draft else "")
    parts = read_parts()
    factory = [p for p in parts if p["factory"]]
    hand = [p for p in parts if not p["factory"]]

    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        check_rules(tmp)
        top = tmp / base
        order = top / "order"
        gerber = tmp / "gerber"
        for d in (order, gerber):
            d.mkdir(parents=True)

        pcb = ("kicad-cli", "pcb")
        jobs = [
            (*pcb, "export", "gerbers", "--check-zones", "--subtract-soldermask",
             "-l", GERBER_LAYERS, "-o", f"{gerber}/", PCB),
            (*pcb, "export", "drill", "--excellon-separate-th", "-o", f"{gerber}/", PCB),
            (*pcb, "export", "step", "--subst-models", "-f", "-o", top / "board.step", PCB),
            (*pcb, "render", "--side", "top", "-o", top / "board-top.png", PCB),
            (*pcb, "render", "--side", "bottom", "-o", top / "board-bottom.png", PCB),
            ("kicad-cli", "sch", "export", "pdf", "-o", top / "schematic.pdf", SCH),
        ]
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(lambda c: run(*c), jobs))

        with zipfile.ZipFile(order / f"{base}-gerber.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(gerber.iterdir()):
                z.write(f, f.name)
        with open(ROTATIONS, newline="") as f:
            rules = list(csv.DictReader(f))
        write_csv(order / f"{base}-bom.csv", ("Comment", "Designator", "Footprint", "LCSC Part #"),
                  [r[:4] for r in group(factory)])
        write_csv(order / f"{base}-cpl.csv",
                  ("Designator", "Mid X", "Mid Y", "Layer", "Rotation"),
                  [(p["ref"], f"{p['x']:.4f}mm", f"{p['y']:.4f}mm", p["side"].capitalize(),
                    f"{jlc_angle(p, rules):g}") for p in factory])
        write_csv(top / "hand-soldering.csv",
                  ("Value", "Designator", "Footprint", "LCSC Part", "Quantity"), group(hand))
        polar = ", ".join(p["ref"] for p in factory if re.match(r"[DQUX]\d", p["ref"]))
        (top / "README.txt").write_text(ORDER.format(
            version=version, base=base, factory=len(factory), hand=len(hand), polar=polar))

        source = top / "source"
        source.mkdir()
        files = run("git", "ls-files", "-z", "--cached", "--others", "--exclude-standard")
        for name in filter(None, files.split("\0")):
            if (ROOT / name).is_file():
                (source / name).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / name, source / name)

        # replace only the files of this version
        OUT.mkdir(exist_ok=True)
        for old in OUT.glob(f"{NAME}-v{version}*"):
            shutil.rmtree(old) if old.is_dir() else old.unlink()
        shutil.make_archive(str(OUT / base), "zip", tmp, base)
        shutil.copytree(top, OUT / base, ignore=shutil.ignore_patterns("source"))

    print(f"Factory places {len(factory)} parts ({len(group(factory))} kinds) on the "
          f"{FACTORY_SIDE} side; {len(hand)} parts are soldered by hand.")
    print("Check in the JLCPCB preview:", polar)
    if args.stock:
        check_stock(parts, args.stock)
    print(f"Done: {OUT / base}.zip")


if __name__ == "__main__":
    main()
