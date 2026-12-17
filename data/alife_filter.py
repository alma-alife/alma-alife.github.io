"""Suitability assessment over families, roles, indicators and cases.

Usage: python alife_filter.py answers.json   or   python alife_filter.py --check
answers.json maps indicator names to values and may contain "roles", a list of role codes.
Data files next to this script: roles.csv, suitability.csv, family_properties.csv, case_data.csv (four files).
"""
import csv, json, re, sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNSTATED = {'not applicable', 'not reported', ''}

def norm(value):
    return re.split(r'[,;(]', str(value).strip().lower())[0].strip()

def load(name):
    with open(HERE / name, encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

DATA = {'cases': load('case_data.csv'), 'rules': load('suitability.csv'), 'families': load('family_properties.csv'),
        'roles': {r['family']: r for r in load('roles.csv')}}
ALL_ROLES = ['OPT', 'DIV', 'EXP', 'DEC', 'GEN', 'CMP']

def offline_families():
    return {f['family'] for f in DATA['families'] if norm(f['operating_mode']).startswith('offline')}

def assess(answers):
    wanted = answers.get('roles') or ([answers['role']] if answers.get('role') else [])
    stated = {k: v for k, v in answers.items() if k not in ('role', 'roles') and norm(v) not in UNSTATED}
    out = {'roles': wanted, 'families': {}, 'feasibility': [], 'cases': [], 'combinations': []}
    for family, levels in DATA['roles'].items():
        for role in (wanted or ALL_ROLES):
            level = levels.get(role, '')
            if not level:
                continue
            conflicts, cautions, checked = [], [], set()
            for rule in DATA['rules']:
                if (rule['family'], rule['role']) != (family, role) or rule['indicator'] not in stated:
                    continue
                checked.add(rule['indicator'])
                allowed = [norm(a) for a in rule['allowed'].split('|')]
                if norm(stated[rule['indicator']]) not in allowed:
                    text = f"{rule['indicator']} = {stated[rule['indicator']]} (needs {rule['allowed']}, {rule['concerns']}: {rule['note']})"
                    (conflicts if rule['type'] == 'required' else cautions).append(text)
            unchecked = sorted({r['indicator'] for r in DATA['rules'] if (r['family'], r['role']) == (family, role)} - checked)
            status = 'conflicts' if conflicts else ('compatible with cautions' if cautions else 'compatible')
            out['families'][(family, role)] = {'level': level, 'status': status, 'conflicts': conflicts,
                                               'cautions': cautions, 'not assessed': unchecked}
    compatible = {f for (f, r), v in out['families'].items() if not v['conflicts']}
    def cases_where(**cond):
        return ', '.join(c['case_id'] for c in DATA['cases'] if all(norm(c[k]) == v for k, v in cond.items()))
    if norm(stated.get('evaluation_cost', '')) == 'high' and norm(stated.get('resource_constraints', '')) == 'time':
        out['feasibility'].append('high evaluation cost under a time budget: expect a fixed budget, surrogate models or offline precomputation (cases ' + cases_where(evaluation_cost='high', resource_constraints='time') + ')')
    if norm(stated.get('timing_constraint', '')) == 'real-time' or norm(stated.get('operating_mode', '')) == 'online':
        offline = sorted(offline_families() & compatible)
        if offline:
            out['feasibility'].append('operation online or in real time: ' + ', '.join(offline) + ' compute offline and need a precomputed result for online use (cases ' + cases_where(operating_mode='offline then online') + ')')
    if norm(stated.get('assurance_required', '')) == 'yes' or norm(stated.get('certification_context', '')) == 'yes':
        out['feasibility'].append('assurance or certification required: no family guarantees it; plan for inspectable output and empirical validation (cases ' + cases_where(assurance_required='yes') + ')')
    for c in DATA['cases']:
        matched = total = 0
        for ind, val in stated.items():
            if ind in c and norm(c[ind]) not in UNSTATED and norm(val) not in UNSTATED:
                total += 1
                matched += norm(c[ind]) == norm(val)
        if wanted:
            total += 1
            matched += c['role_primary'] in wanted or c['role_secondary'] in wanted
        out['cases'].append((c['case_id'], c['family'], c['role_primary'] + ('+' + c['role_secondary'] if c['role_secondary'] else ''),
                             matched, total, c['reported_limitations']))
    out['cases'].sort(key=lambda x: (-(x[3] / x[4] if x[4] else 0), -x[3]))
    if len(wanted) > 1:
        ok = {(f, r) for (f, r), v in out['families'].items() if not v['conflicts']}
        for f in sorted({f for (f, r) in ok}):
            if set(wanted) <= {r for (g, r) in ok if g == f}:
                out['combinations'].append(f"{f} covers all requested roles")
        for f1, f2 in combinations(sorted({f for (f, r) in ok}), 2):
            if set(wanted) <= {r for (g, r) in ok if g in (f1, f2)}:
                out['combinations'].append(f"{f1} + {f2} cover the requested roles together")
    for c in DATA['cases']:
        if c['role_secondary'] and (not wanted or {c['role_primary'], c['role_secondary']} & set(wanted)):
            out['combinations'].append(f"{c['case_id']}: {c['family']} in {c['role_primary']} with {c['role_secondary']}")
    return out

def internal_consistency():
    """Each case against its own family and primary role, and how many families remain compatible for its role."""
    failures, compatible_counts = [], []
    for c in DATA['cases']:
        answers = {k: v for k, v in c.items() if v and k not in ('case_id', 'bibkey', 'family', 'role_primary', 'role_secondary')}
        answers['roles'] = [c['role_primary']]
        res = assess(answers)
        own = res['families'].get((c['family'], c['role_primary']))
        if own is None or own['conflicts']:
            failures.append((c['case_id'], own['conflicts'] if own else 'family has no such role'))
        compatible_counts.append((c['case_id'], sorted({f for (f, r), v in res['families'].items() if not v['conflicts']})))
    return failures, compatible_counts

def main(argv):
    if len(argv) < 2:
        print(__doc__)
        return
    if argv[1] == '--check':
        failures, counts = internal_consistency()
        print(failures or 'all cases satisfy the requirements of their own family and role')
        for case, fams in counts:
            print(f"{case:4} {len(fams)} compatible: {', '.join(fams)}")
        print('mean compatible families per case:', round(sum(len(f) for _, f in counts) / len(counts), 2))
        return
    with open(argv[1], encoding='utf-8') as f:
        res = assess(json.load(f))
    print('roles:', res['roles'])
    for (family, role), v in res['families'].items():
        print(f"{family:48} {role} {v['level']} {v['status']}")
        for t in v['conflicts']:
            print('   conflict:', t)
        for t in v['cautions']:
            print('   caution: ', t)
        if v['not assessed']:
            print('   not assessed:', ', '.join(v['not assessed']))
    print('\nfeasibility:')
    for t in res['feasibility']:
        print('  ', t)
    print('\nnearest cases (share of agreeing stated indicators, then count; roles counted once, primary or secondary):')
    for c in res['cases'][:5]:
        print(f"   {c[0]:4} {c[1]:48} {c[2]:8} {c[3]}/{c[4]}")
    print('\ncombinations:')
    for t in res['combinations']:
        print('  ', t)

if __name__ == '__main__':
    main(sys.argv)
