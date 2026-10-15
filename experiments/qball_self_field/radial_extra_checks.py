"""Independent amplitude and time-step checks of radial_evolution.py."""
import json
from pathlib import Path
import numpy as np
from einstein_qball import solve
from radial_evolution import evolution


def main():
    directory=Path(__file__).parent
    data=json.loads((directory/'radial_evolution_series.json').read_text())
    base=np.array(data['dr_0.05_amplitude_0.0'])
    pert=np.array(data['dr_0.05_amplitude_0.002'])
    prev=None
    for kappa in [1e-6,.001,.01,.03]:
        sol,row=solve(100,kappa,prev,L=120,tol=2e-8)
        if not sol.success:raise RuntimeError(row)
        prev=sol
    half,meta_half=evolution(sol,100,.03,.05,.001)
    fine_t,meta_t=evolution(sol,100,.03,.05,.002,time_step_factor=.1)
    signal=pert[:,1]-base[:,1]
    defect=(half[:,1]-base[:,1])*2-signal
    result=dict(half_amplitude=meta_half,halved_time_step=meta_t,
       linear_scaling_max_relative_defect=float(max(abs(defect))/max(abs(signal))),
       halved_time_step_max_central_amplitude_change=float(max(abs(fine_t[:,1]-pert[:,1]))),
       halved_time_step_max_mass_change=float(max(abs(fine_t[:,3]-pert[:,3]))))
    print(json.dumps(result,indent=2))
    (directory/'radial_extra_results.json').write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':main()
