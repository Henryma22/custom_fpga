#!/usr/bin/env python3
"""Extract native Rev D pin, placement, and power-zone geometry for the plan drawing."""
import json
from collections import Counter
from pathlib import Path

import sexpdata

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BOARD = ROOT / 'global-replan/latest-preview/XC7Z015_RevD.kicad_pcb'
NETLIST = ROOT / 'full-function-baseline/03_Schematic/XC7Z015_RevD/XC7Z015_RevD.enet'


def get(node, name):
    return next((v for v in node if isinstance(v, list) and str(v[0]) == name), None)


def category(net):
    if net.startswith('GPIO_A_'): return 'GPIO A'
    if net.startswith('GPIO_B_'): return 'GPIO B'
    if net.startswith('DDR_'): return 'DDR'
    if net.startswith('HDMI_'): return 'HDMI'
    if net.startswith(('PCIE_', 'GTP_', 'PER_')): return 'PCIe/GTP'
    if net.startswith(('ETH_', 'RGMII_')): return 'ETH'
    if net.startswith('SFP'): return 'SFP'
    if net.startswith(('USB_', 'JTAG_', 'UART_')): return 'USB/Control'
    if net.startswith(('PWR_', 'GND')): return 'Power/GND'
    return 'Other/NC'


def main():
    board = sexpdata.load(BOARD.open())
    netlist = json.loads(NETLIST.read_text())
    u1 = next(c for c in netlist['components'].values() if c['props'].get('Designator') == 'U1')['pinInfoMap']
    footprints = {}
    for fp in board:
        if not isinstance(fp, list) or str(fp[0]) != 'footprint': continue
        ref = next((x[2] for x in fp if isinstance(x, list) and str(x[0]) == 'property' and x[1] == 'Reference'), None)
        if ref:
            tf = get(fp, 'transform')
            xy = get(tf, 'translate')[1:3]
            footprints[ref] = {'ref': ref, 'x': xy[0], 'y': xy[1], 'angle': get(tf, 'rotate')[1], 'node': fp}
    core = footprints['U1']
    assert core['angle'] == -90, 'Pad coordinate conversion must be updated if U1 is rotated.'
    pins = []
    for pad in core['node']:
        if not isinstance(pad, list) or str(pad[0]) != 'pad': continue
        ball = str(pad[1]); px, py = get(pad, 'at')[1:3]
        original = u1[ball]['net']; candidate = get(pad, 'net')[1] if get(pad, 'net') else ''
        pins.append({'ball':ball, 'x':round(core['x']-py,4), 'y':round(core['y']+px,4),
                     'baseline':original,'preview':candidate,'function':u1[ball]['name'],
                     'group':category(original), 'changed':original != candidate})
    assert len(pins) == 484
    assert any(p['ball']=='M19' and p['preview']=='DDR_A0' and (p['x'],p['y'])==(155.0,97.0) for p in pins)
    visible = ['J5','J10','J13','J6','J12','J11','J7','J8','J9','J15','J3','U1','U2']
    placement = [{k:footprints[ref][k] for k in ('ref','x','y','angle')}
                 for ref in visible if ref in footprints]
    zones = []
    for zone in board:
        if not isinstance(zone,list) or str(zone[0])!='zone':continue
        ly=get(zone,'layer');net=get(zone,'net')
        if not ly or not net or net[1] in ('', 'GND'):continue
        pts=get(get(zone,'polygon'),'pts')
        if not pts:continue
        xy=[p[1:3] for p in pts if isinstance(p,list) and str(p[0])=='xy']
        if len(xy)>2:zones.append({'layer':ly[1],'net':net[1],'xy':xy})
    rows = json.loads((HERE/'audit.json').read_text())
    import csv
    cells=list(csv.DictReader((HERE/'reservations.csv').open()))
    convergence = json.loads((HERE/'convergence_summary.json').read_text())
    with (HERE/'trunk_gates.csv').open() as stream:
        trunk = list(csv.DictReader(stream))
    data={'title':'XC7Z015 Rev D · Four-layer layout plan', 'pins':pins,'placement':placement,
          'zones':zones,'cells':cells,'audit':rows,
          'counts':dict(Counter(p['group'] for p in pins)),
          'convergence':convergence,'trunk_hotspots':trunk}
    (HERE/'diagram_data.json').write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n')
    print('pin count',len(pins),'zone count',len(zones),'cells',len(cells))

if __name__=='__main__':main()
