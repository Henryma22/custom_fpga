#!/usr/bin/env python3
"""Replay the stored 2 mm *abstract* route model to expose unresolved capacity risks.

No native CAD routing is performed. All outputs are evidence from committed trial files.
"""
import csv
import json
import math
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
FIRST = ROOT / 'global-replan/first-round'
TRIAL = ROOT / 'global-replan/latest-preview'
GRID = 49
NODES_PER_LAYER = GRID * GRID
LAYERS = ('L1', 'L3', 'L4', 'L6')
XS = (106, 126, 140, 160, 181, 193)
YS = (58, 86, 109, 128, 140)


def read_csv(name):
    with name.open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream))


def node(node_id):
    layer, idx = divmod(node_id, NODES_PER_LAYER)
    if layer not in range(4):
        raise ValueError(f'Unexpected grid node {node_id}')
    yi, xi = divmod(idx, GRID)
    return LAYERS[layer], 101 + 2 * xi, 53 + 2 * yi


def cell(x, y):
    for yi in range(len(YS)-1):
        for xi in range(len(XS)-1):
            if XS[xi] <= x < XS[xi+1] and YS[yi] <= y < YS[yi+1]:
                return f'R{yi+1}C{xi+1}'
    return 'board perimeter / outside study window'


def group_name(net):
    if net in ('GND',) or net.startswith('PWR_'): return 'Supply'
    if net.startswith('CORE_POR_') or net.startswith('AUX_POR_'): return 'Reset/PG'
    return 'Other'


def sector(p):
    dx, dy = p['x']-149, p['y']-96.6
    if abs(dx) > abs(dy): return 'E' if dx > 0 else 'W'
    return 'S' if dy > 0 else 'N'


def write_rows(name, headers, records):
    with (HERE / name).open('w', newline='', encoding='utf-8') as out:
        writer = csv.writer(out, lineterminator='\n')
        writer.writerow(headers)
        writer.writerows(records)


def main():
    trial = json.loads((TRIAL / 's11v13_final.json').read_text())
    gates = {tuple(sorted(g[:2])): g for g in trial['gates']}
    counts, routes_per_gate, transitions = Counter(), defaultdict(list), Counter()
    for r in trial['routes']:
        assert r['path'], r
        for a, b in zip(r['path'],r['path'][1:]):
            key = tuple(sorted((a,b)))
            counts[key] += 1
            if a//NODES_PER_LAYER != b//NODES_PER_LAYER:
                transitions[r['group']] += 1
            if key in gates:
                routes_per_gate[key].append((r['group'], r['net']))
    assert all(counts[k] == g[3] for k, g in gates.items())
    assert all(v[3] <= v[2] for v in gates.values())
    assert len(gates) == 4150
    assert len(trial['routes']) == 661
    assert all(node(a)[1:]==node(b)[1:] and node(a)[0]!=node(b)[0]
               for a,b in counts.keys()-gates.keys())
    first_corridors = read_csv(FIRST / 'corridors.csv')
    first_exits = read_csv(FIRST / 'escapes.csv')
    last_exits = read_csv(TRIAL / 's11v13_exits.csv')
    # A first-round edge confirms the exact coordinate and layer indexing.
    known = next(x for x in first_corridors if x['layer']=='L1' and x['x1']=='181'
                 and x['y1']=='55' and x['x2']=='183' and x['y2']=='55')
    assert (node(89),node(90)) == ((known['layer'],181,55),(known['layer'],183,55))
    # Another source checks same-cell cross-layer indexing without treating those edges as lanes.
    a,b = trial['routes'][0]['path'][:2]
    assert node(a)[1:] == node(b)[1:] and node(a)[0] != node(b)[0]
    demand = Counter();hotspots=Counter();unsafe=Counter();rows=[]
    for key,g in gates.items():
        la,xa,ya=node(g[0]);lb,xb,yb=node(g[1]);assert la==lb
        cap,occupied=g[2:4]
        deficit=max(0, math.ceil(occupied/0.8)-cap)
        shared=occupied>=2
        where=cell((xa+xb)/2,(ya+yb)/2)
        groups=Counter(group for group,net in routes_per_gate[key])
        nets=sorted({net for group,net in routes_per_gate[key]})
        if deficit and shared:
            demand[la]+=1;hotspots[where]+=1
            for group in groups:unsafe[group]+=1
        rows.append((la,xa,ya,xb,yb,where,cap,occupied,cap-occupied,deficit,
                     int(shared),';'.join(f'{k}:{v}' for k,v in sorted(groups.items())),
                     ';'.join(nets)))
    route_rows=[]
    for route in trial['routes']:
        path=route['path']
        used=[tuple(sorted((a,b))) for a,b in zip(path,path[1:])]
        tight=[k for k in used if k in gates and gates[k][2]==gates[k][3]]
        low=[k for k in used if k in gates and gates[k][3]>0.8*gates[k][2]
             and gates[k][3]>=2]
        layer_swaps=sum(a//NODES_PER_LAYER != b//NODES_PER_LAYER
                        for a,b in zip(path,path[1:]))
        route_rows.append((route['net'],route['group'],route['start'],route['end'],
            node(path[0])[0],node(path[-1])[0],len(path)-1,layer_swaps,
            len(tight),len(low),';'.join(sorted({
                f'{node(k[0])[0]}:{node(k[0])[1]},{node(k[0])[2]}-'
                f'{node(k[1])[1]},{node(k[1])[2]}' for k in low})),
            'Model only, not verified CAD connectivity'))
    write_rows('route_request_ledger.csv',
        ('net','group','start_pad','end_pad','model_start_layer','model_end_layer',
         'model_steps','model_layer_changes','zero_spare_used_gates',
         'shared_below_20pct_used_gates','low_spare_gate_coordinates',
         'verification_status'),
        sorted(route_rows,key=lambda r:(-r[9],-r[8],r[1],r[0],r[2])))
    rows.sort(key=lambda r:(-r[9],-int(r[6]==r[7]),-r[7],r[0],r[1],r[2]))
    write_rows('trunk_gates.csv', ('layer','x1_mm','y1_mm','x2_mm','y2_mm','cell',
               'model_lanes','model_occupied','model_spare','lanes_to_20pct_spare',
               'shared_by_two_or_more_routes','groups','nets'),
               [r for r in rows if r[10] and r[9]])
    groups=sorted(set(x['group'] for x in first_exits+last_exits))
    old=defaultdict(Counter);new=defaultdict(Counter)
    for e in first_exits:old[e['group']][f"{e['state']}:{e['exit_layer'] or '-'}"]+=1
    for e in last_exits:new[e['group']][f"{e['state']}:{e['exit_layer'] or '-'}"]+=1
    write_rows('escape_progress.csv',('group','first_total','first_open','first_L3_via',
               'trial_total','trial_front_L1','trial_via_L3','trial_via_L4',
               'trial_via_L6','trial_local','trial_supply','model_layer_swaps'),
               [(group,sum(old[group].values()),old[group]['open:-'],old[group]['via:L3'],
                 sum(new[group].values()),new[group]['front:L1'],new[group]['via:L3'],
                 new[group]['via:L4'],new[group]['via:L6'],
                 new[group]['local:L6'],new[group]['supply:-'],transitions[group])
                for group in groups])
    pins=json.loads((HERE / 'diagram_data.json').read_text())['pins']
    pcounts=Counter((p['group'],sector(p),p['changed']) for p in pins)
    write_rows('pin_sectors.csv',('schematic_group','physical_sector','ball_count',
                                'trial_net_mismatches'),
               [(group,side,sum(pcounts[group,side,changed] for changed in (False,True)),
                 pcounts[group,side,True])
                for group in sorted({p['group'] for p in pins}) for side in ('N','E','S','W')
                if sum(pcounts[group,side,changed] for changed in (False,True))])
    exits={e['U1']:e for e in last_exits}
    assert len(exits)==len(last_exits)==437
    assert len(pins)==484
    assert all(p['ball'] in exits or not p['baseline'] for p in pins)
    assert all(p['preview']==exits[p['ball']]['net'] and
               abs(p['x']-float(exits[p['ball']]['x']))<0.0001 and
               abs(p['y']-float(exits[p['ball']]['y']))<0.0001
               for p in pins if p['ball'] in exits)
    write_rows('ball_exit_ledger.csv',
        ('ball','schematic_net','trial_net','function','schematic_group','x_mm','y_mm',
         'sector','trial_exit_state','trial_exit_layer','exit_x_mm','exit_y_mm',
         'net_mismatch','authorization'),
        [(p['ball'],p['baseline'],p['preview'],p['function'],p['group'],p['x'],p['y'],
          sector(p),exits.get(p['ball'],{}).get('state','NC / no trial exit'),
          exits.get(p['ball'],{}).get('exit_layer',''),
          exits.get(p['ball'],{}).get('end_x',''),exits.get(p['ball'],{}).get('end_y',''),
          int(p['changed']),'Unapproved trial pin swap' if p['changed'] else
          ('No route requested for NC' if p['ball'] not in exits else 'Exit only, not end-to-end'))
         for p in sorted(pins,key=lambda p:p['ball'])])
    drc=json.loads((TRIAL/'drc.json').read_text())
    net_missing=Counter()
    for issue in drc['unconnected_items']:
        descriptions=[x['description'] for x in issue['items']]
        names={m.group(1) for text in descriptions if (m:=re.search(r'\[([^\]]+)\]',text))}
        assert len(names)==1, descriptions
        net_missing[names.pop()]+=1
    write_rows('unconnected_net_ledger.csv',
        ('net','missing_connection_items','endpoint_refs','endpoint_locations',
         'triage'),
        [(net,sum(1 for issue in drc['unconnected_items']
                     if f'[{net}]' in issue['items'][0]['description']),
          ';'.join(sorted({m.group(1) for issue in drc['unconnected_items']
                     if f'[{net}]' in issue['items'][0]['description']
                     for item in issue['items']
                     if (m:=re.search(r'\sof\s([\w]+)\s',item['description']))})),
          ';'.join(sorted({cell(item['pos']['x'],item['pos']['y'])
                     for issue in drc['unconnected_items']
                     if f'[{net}]' in issue['items'][0]['description']
                     for item in issue['items']})),
          'Re-plan supply distribution and return; do not assign to signal-lane budget'
             if net=='GND' or net.startswith('PWR_') else
          'Reserve dedicated short reset/sense path; check exact native endpoints')
         for net in sorted(net_missing, key=lambda n:-net_missing[n])])
    groups_in_first=('GPIO_A','GPIO_B','DDR','HDMI','ETH','SD','FTDI','USB-A',
                     'PCIe','SFP','QSPI','Aux')
    write_rows('legacy_overflows.csv',
        ('layer','x1_mm','y1_mm','x2_mm','y2_mm','model_lanes',
         'model_occupied','model_over','groups','planning_action'),
        [(r['layer'],r['x1'],r['y1'],r['x2'],r['y2'],r['lanes'],r['occupied'],
          r['over'],';'.join(f"{g}:{r[g]}" for g in groups_in_first if int(r[g])),
          'Redesign/measure physical bottleneck before sharing this cut')
         for r in first_corridors if int(r['over'])>0])
    first_over=Counter(x['layer'] for x in first_corridors if int(x['over'])>0)
    first_tight=Counter(x['layer'] for x in first_corridors
                        if int(x['occupied'])>=int(x['lanes']))
    model_tight=Counter(node(g[0])[0] for g in gates.values() if g[2]==g[3])
    model_under20=Counter(node(g[0])[0] for g in gates.values() if g[3]>0.8*g[2])
    summary={
        'source':'First-round corridors and s11v13 stored abstract routes/gates, not new routed copper',
        'grid':'49 x 49 points, x=101+2i and y=53+2j mm, 2 mm pitch',
        'first_round_used_edges':len(first_corridors),
        'first_round_over_capacity':dict(first_over),
        'first_round_zero_spare':dict(first_tight),
        'trial_route_requests':len(trial['routes']),
        'trial_distinct_route_nets':len({r['net'] for r in trial['routes']}),
        'trial_used_gates':len(gates),
        'trial_capacity_overflows':sum(1 for g in gates.values() if g[3]>g[2]),
        'trial_zero_spare_gates_by_layer':dict(model_tight),
        'trial_below_20pct_spare_gates_by_layer':dict(model_under20),
        'trial_shared_below_20pct_by_layer':dict(demand),
        'trial_shared_below_20pct_by_group':dict(unsafe),
        'trial_shared_hotspots_by_cell':dict(hotspots),
        'trial_single_lane_terminal_or_local_gates_at_full_occupancy':
             sum(1 for g in gates.values() if g[2]==g[3]==1),
        'trial_gates_full_shared':sum(1 for g in gates.values() if g[2]==g[3] and g[3]>=2),
        'trial_paths_layer_transitions':sum(transitions.values()),
        'trial_paths_layer_transitions_by_group':dict(transitions),
        'trial_model_route_edges_not_in_gate_table':len(set(counts)-set(gates)),
        'drc_missing_connection_items_by_net':dict(net_missing),
        'drc_caveat':'Missing items may be truncated; zero listed signal items does not prove signal completion.',
        'constraint_caveat':'20% spare is assessed only on SHARED used gates (>=2 routes). Single-lane endpoints require dedicated review. All untraversed channels and BGA local escapes are not modeled as proof of feasible rerouting.',
    }
    (HERE/'convergence_summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:summary[k] for k in (
        'first_round_over_capacity','trial_zero_spare_gates_by_layer',
        'trial_shared_below_20pct_by_layer','trial_shared_hotspots_by_cell',
        'drc_missing_connection_items_by_net')},ensure_ascii=False))


if __name__=='__main__':main()
