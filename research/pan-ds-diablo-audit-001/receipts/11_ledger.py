import json,hashlib,numpy as np,glob
rec='/home/claude/rerun/PAN-DS-REF-IVP-001/runs/003/'
g0=json.load(open(rec+'gate-results.json'))['energy_and_raychaudhuri']['evidence']
g1=json.load(open('out/rerun/gate-results.json'))['energy_and_raychaudhuri']['evidence']
rows=[]
for n in ['stationary','slow_amplitude','slow_half','slow_velocity','mixed_coarse','mixed_medium','mixed_tight','mixed_algebraic']:
    x=json.load(open(f'out/x_{n}.json'))
    rows.append(dict(case=n,raw_defect_over_loss=dict(recorded=g0[n]['defect_over_resolved_loss'],diablo_rerun_of_submitted_code=g1[n]['defect_over_resolved_loss'],diablo_evaluator=x['raw_over_loss']),
      dq_vs_stored=x['dq_vs_stored'],shear_force_dV_dalpha_max=x['force_da_max'],full10_shear_departure_d=x['full_shear_departure_d'],full10_minus_restricted_q=x['full_minus_restricted_q']))
    print(n,["%.4g"%v if v is not None else None for v in rows[-1]['raw_defect_over_loss'].values()],"dq %.1e dep %.2e q %.2e"%(x['dq_vs_stored'],x['full_shear_departure_d'][2],x['full_minus_restricted_q']))
H0=0.01831976829626679
full=np.sqrt([3.058794e-02,8.034395e-01,2.064836,2.632188,5.915021,7.481678,4825.811,4938.480,5054.896,19740.27])/H0
print("full m/H",np.round(full,4))
ledger=dict(
 verdicts=dict(replay_numerics="PASS",replay_provenance_and_independence="PARTIAL",kinetic_derivation="PARTIAL",
   fixed_shear_consistency_in_reference_potential_plus_EH_metric="FAIL",physical_consistency_full_compactification="BLOCKED"),
 dispositions=dict(PAN_DS_001="PARTIAL",matched_physical_integration="BLOCKED",merge_publication="NOT AUTHORIZED"),
 audited=dict(pr=354,commit="63add203324976248036a65ba1a17fd1dcbcbc79",upstream="17e778f1a80e3e3f0ec495c77283360f00e2feb4"),
 cases=rows,full10_m_over_H=full.tolist(),
 unresolved=["kinetic energy of the minimised exact flux mode lambda_*(fields)","warp/lapse/shift constraint corrections","gauge reduction and compensators","18 other off-diagonal metric components assumed projected out","moving localized profiles","manuscript kinetic section not read by Diablo"])
json.dump(ledger,open('gate_ledger.json','w'),indent=1)
