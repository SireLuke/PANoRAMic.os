import json
def rows(result):
    table={}
    for k in ['outward','inward','baseline','quiet']:
        table[k]=[[round(v,10) for v in (r['visible'],r['hidden'],r['total'],max(r['weak_bound'],r['power_bound']),
                     r['transfer'],r['visible_rate'],r['hidden_rate'])] for r in result['runs'][k]['history']]
    return table
