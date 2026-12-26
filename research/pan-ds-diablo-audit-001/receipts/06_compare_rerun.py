import json,numpy as np
A='/home/claude/rerun/PAN-DS-REF-IVP-001/runs/003/'; B='out/rerun/'
for n in ['stationary','slow_amplitude','slow_half','slow_velocity','mixed_coarse','mixed_medium','mixed_tight','mixed_algebraic']:
    a=json.load(open(A+n+'.json')); b=json.load(open(B+n+'.json'))
    x,y=np.array(a['series']),np.array(b['series'])
    print(f"{n:16s} q {np.max(abs(x[:,:7]-y[:,:7])):.2e} p {np.max(abs(x[:,7:14]-y[:,7:14])):.2e} E {np.max(abs(np.array(a['scalar_energy'])-np.array(b['scalar_energy']))):.2e} identical={np.array_equal(x,y)}")
ga=json.load(open(A+'gate-results.json')); gb=json.load(open(B+'gate-results.json'))
print("verdicts identical:",{k:ga[k]['status'] for k in ga}=={k:gb[k]['status'] for k in gb})
for k,v in gb['energy_and_raychaudhuri']['evidence'].items():
    r=v['defect_over_resolved_loss']; print("raw",k,None if r is None else round(r,5), "OVER 1%" if r and r>.01 else "")
