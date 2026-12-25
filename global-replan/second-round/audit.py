#!/usr/bin/env python3
"""Repeatable *pre-routing* audit; does not modify native EDA sources."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

import sexpdata
from shapely.affinity import rotate, translate
from shapely.geometry import Polygon, box
from shapely.ops import unary_union

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE = ROOT / "full-function-baseline"
PREVIEW = ROOT / "global-replan/latest-preview"
BOARD = PREVIEW / "XC7Z015_RevD.kicad_pcb"
SCHEMATIC = BASE / "03_Schematic/XC7Z015_RevD/XC7Z015_RevD.enet"
LAYERS = {"L1": "F.Cu", "L3": "In2.Cu", "L4": "In3.Cu", "L6": "B.Cu"}
# Inset, *interior* 87 x 82 mm study window; excludes edge connectors and PCIe fingers.
XS = [106, 126, 140, 160, 181, 193]
YS = [58, 86, 109, 128, 140]
# One owner per cell per layer; these are proposed envelopes, not routed copper.
OWNERS = [
    [("USB-C data",)*3, ("HDMI",)*3, ("USB-A",)*3,
     ("USB-A",)*3, ("ETH",)*3],
    [("GPIO B",)*3, ("GPIO B",)*3, ("U1 escape",)*3,
     ("DDR",)*3, ("SD/QSPI",)*3],
    [("SFP",)*3, ("SFP",)*3, ("U1 south escape",)*3,
     ("GPIO A",)*3, ("GPIO A",)*3],
    [("SFP", "Aux/power", "Aux/power"), ("SFP", "Aux/power", "Aux/power"),
     ("PCIe",)*3, ("GPIO A",)*3, ("Power ingress",)*3],
]


def children(node, key):
    return [x for x in node if isinstance(x, list) and str(x[0]) == key]


def child(node, key):
    return next((x for x in node if isinstance(x, list) and str(x[0]) == key), None)


def coords(poly):
    points = child(poly, "pts")
    if not points:
        return None
    xy = [tuple(p[1:3]) for p in children(points, "xy")]
    return Polygon(xy).buffer(0) if len(xy) > 2 else None


def footprint_geometry(fp):
    tf = child(fp, "transform")
    xy = child(tf, "translate")[1:3]
    angle = child(tf, "rotate")[1]
    side = child(fp, "layer")[1]
    ref = next((str(p[2]) for p in children(fp, "property") if p[1] == "Reference"), None)
    courtyard_layer = side.replace(".Cu", ".CrtYd")
    poly = []
    for r in children(fp, "fp_rect"):
        if child(r, "layer")[1] != courtyard_layer:
            continue
        a = child(r, "start")[1:3]
        b = child(r, "end")[1:3]
        rect = box(min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1]))
        poly.append(translate(rotate(rect, angle, origin=(0, 0)), *xy))
    return ref, tuple(xy), angle, side, unary_union(poly) if poly else None


def main():
    schematic = json.loads(SCHEMATIC.read_text())
    board = sexpdata.load(BOARD.open())
    components = {c["props"]["Designator"]: c for c in schematic["components"].values()
                  if c["props"].get("Designator")}
    fp = {r: x for x in children(board, "footprint")
          if (r := footprint_geometry(x)[0])}
    placement = {r: footprint_geometry(x) for r, x in fp.items()}
    pads = {r: {str(p[1]): child(p, "net")[1] if child(p, "net") else ""
                for p in children(x, "pad")} for r, x in fp.items()}
    u1 = components["U1"]["pinInfoMap"]
    schematic_u1 = {pin: p["net"] for pin, p in u1.items()}
    pcb_u1 = pads["U1"]
    # The candidate GPIO re-map is on the trial PCB but *not* in the native schematic.
    u1_mismatch = sorted((pin, net, pcb_u1.get(pin)) for pin, net in schematic_u1.items()
                         if pcb_u1.get(pin) != net)
    pin_plan = list(csv.DictReader((PREVIEW / "pin_plan.csv").open(encoding="utf-8-sig")))
    old = {p["GPIO"]: p["old_ball"] for p in pin_plan}
    new = {p["GPIO"]: p["candidate_ball"] for p in pin_plan}
    assert len(pin_plan) == len(old) == len(set(new.values())) == 96
    assert all(schematic_u1[p["old_ball"]] == p["GPIO"] for p in pin_plan)
    assert all(pcb_u1[p["candidate_ball"]] == p["GPIO"] for p in pin_plan)
    assert all(u1[p["candidate_ball"]]["name"] == p["function"] for p in pin_plan)
    assert all(u1[p["candidate_ball"]]["name"].split("_")[-1] == p["function"].split("_")[-1]
               for p in pin_plan)
    assert sum(old[p["GPIO"]] != new[p["GPIO"]] for p in pin_plan) == 41

    drc = json.loads((PREVIEW / "drc.json").read_text())
    issues = Counter((v["type"], v["severity"]) for v in drc["violations"])
    issues.update(Counter((v["type"], v["severity"]) for v in drc["unconnected_items"]))
    zones = defaultdict(list)
    for z in children(board, "zone"):
        layer = child(z, "layer")
        net = child(z, "net")
        if layer and net and net[1] not in {"", "GND"}:
            p = coords(child(z, "polygon"))
            if p and not p.is_empty:
                zones[layer[1]].append(p)
    power = {ly: unary_union(zones[ly]) if zones[ly] else Polygon()
             for ly in LAYERS.values()}
    segments = Counter(child(x, "layer")[1] for x in children(board, "segment"))
    result = []
    for row in range(4):
        for col in range(len(XS) - 1):
            cell = box(XS[col], YS[row], XS[col + 1], YS[row + 1])
            area = cell.area
            for idx, (label, layer) in enumerate((("L1", "F.Cu"), ("L4", "In3.Cu"), ("L6", "B.Cu"))):
                masked = cell.intersection(power[layer]).area
                result.append((f"R{row + 1}C{col + 1}",
                               OWNERS[row][col][idx], label, *cell.bounds,
                               round(area, 2), round(masked, 2),
                               round(max(0, area - masked), 2)))
            masked = cell.intersection(power["In2.Cu"]).area
            result.append((f"R{row + 1}C{col + 1}", OWNERS[row][col][1], "L3",
                           *cell.bounds, round(area, 2), round(masked, 2),
                           round(max(0, area - masked), 2)))
    headers = ("cell", "owner", "layer", "x_min_mm", "y_min_mm", "x_max_mm", "y_max_mm",
               "cell_mm2", "power_zone_mm2", "signal_reserved_mm2_upper_bound")
    with (HERE / "reservations.csv").open("w", newline="") as out:
        w = csv.writer(out, lineterminator="\n")
        w.writerow(headers)
        w.writerows(result)

    group_area = defaultdict(float)
    for cell, owner, layer, *geometry in result:
        group_area[owner, layer] += geometry[-1]
    legacy_groups = {"USB-C data": "FTDI", "HDMI": "HDMI", "USB-A": "USB-A",
                     "ETH": "ETH", "GPIO B": "GPIO_B", "DDR": "DDR",
                     "SD/QSPI": "SD", "SFP": "SFP", "PCIe": "PCIe",
                     "GPIO A": "GPIO_A", "Aux/power": "Aux"}
    legacy_demand = list(csv.DictReader((ROOT / "global-replan/first-round/budget.csv").open(encoding="utf-8-sig")))
    with (HERE / "layer_budget.csv").open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(("zone", "layer", "legacy_track_strip_demand_mm2",
                         "proposed_gross_reserved_mm2_upper_bound",
                         "gross_difference_mm2_NOT_routable_margin", "decision"))
        for name in ("USB-C data", "HDMI", "USB-A", "ETH", "GPIO B", "DDR",
                     "SD/QSPI", "SFP", "PCIe", "GPIO A", "U1 escape",
                     "U1 south escape", "Aux/power", "Power ingress"):
            for layer in LAYERS:
                area = round(group_area[name, layer], 2)
                source = legacy_groups.get(name)
                demand = round(sum(float(row[f"{layer}_mm2"]) for row in legacy_demand
                                   if row["分区"] == source), 2) if source else None
                writer.writerow((name, layer, "" if demand is None else demand, area,
                                 "" if demand is None else round(area - demand, 2),
                                 "CONDITIONAL: power/return and lane gate" if layer == "L3"
                                 else "STUDY ONLY; no validated capacity"))

    # A deliberate reject test: the tempting shortcut "move J11 down into the empty SE".
    jref, jxy, _, side, jpoly = placement["J11"]
    relocated = translate(jpoly, yoff=9.5)
    collisions = sorted(((r, round(relocated.intersection(poly).area, 3))
                         for r, (_, xy, ang, s, poly) in placement.items()
                         if r != jref and s == side and poly and relocated.intersection(poly).area > 0.01),
                        key=lambda item: -item[1])
    demand = list(csv.DictReader((ROOT / "global-replan/first-round/budget.csv").open(encoding="utf-8-sig")))
    legacy = {layer: round(sum(float(p[f"{layer}_mm2"]) for p in demand), 2) for layer in LAYERS}
    report = {
        "sources": {"schematic": str(SCHEMATIC.relative_to(ROOT)), "pcb": str(BOARD.relative_to(ROOT)),
                    "drc": str((PREVIEW / "drc.json").relative_to(ROOT))},
        "scope": "pre-routing paper/geometry audit only, not an autorouter, native DRC, or SI sign-off",
        "schematic_refs": len(components), "pcb_footprints": len(fp),
        "u1_pin_mismatch_count": len(u1_mismatch),
        "u1_pin_mismatch_sample": u1_mismatch[:12],
        "gpio_candidate_changes": sum(old[g] != new[g] for g in old),
        "preview_segments_by_layer": dict(segments),
        "drc_issues": {f"{k[0]}:{k[1]}": v for k, v in issues.items()},
        "first_round_track_strip_demand_mm2": legacy,
        "study_window_mm2": (XS[-1] - XS[0]) * (YS[-1] - YS[0]),
        "warning": "Reserved geometry is an optimistic upper bound: pads, vias, clearance, current, return path, tuning and local access have NOT been removed. Never compare it directly with track-strip demand.",
        "j11_down_9_5mm_collisions": collisions,
        "j11_original_center_mm": list(jxy),
        "j11_trial_center_mm": [jxy[0], jxy[1] + 9.5],
    }
    (HERE / "audit.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
    print(f"Audited {len(fp)} footprints; {len(u1_mismatch)} U1 pin mismatches; "
          f"{len(collisions)} J11 relocation collisions; "
          f"{sum(v for k, v in issues.items() if k[1] == 'error')} DRC errors")
    print("Wrote audit.json, reservations.csv and layer_budget.csv")


if __name__ == "__main__":
    main()
