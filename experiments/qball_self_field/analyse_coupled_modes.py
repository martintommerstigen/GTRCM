"""Summarise finite-domain mode checks and kinematic radiation thresholds."""
import json
from pathlib import Path
import numpy as np


def main():
    directory=Path(__file__).parent
    rows=json.loads((directory/'coupled_radial_modes_results.json').read_text())
    row=next(r for r in rows if r['Q']==500 and r['dr']==.1 and r['L']==60)
    Omega=row['lowest_angular_frequencies'][0];omega=row['omega']
    frozen=row['fixed_geometry_comparison']['lowest_angular_frequencies'][0]
    harmonics=[]
    for n in range(1,5):
        sideband=omega+n*Omega
        harmonics.append(dict(n=n,upper_sideband_frequency=sideband,
            propagates_at_infinity=bool(sideband>1),
            wave_number=float(np.sqrt(sideband*sideband-1)) if sideband>1 else None))
    out=dict(Q=500,kappa=.1,dr=.1,L=60,full_lowest_frequency=Omega,
       fixed_geometry_lowest_frequency=frozen,
       relative_frequency_shift=Omega/frozen-1,
       radial_cycles_per_phase_cycle=Omega/omega,harmonics=harmonics,
       radiation_threshold=1-omega,
       max_stationary_residual=max(r['stationary_residual'] for r in rows),
       largest_real_part_lambda_squared=max(r['largest_real_part_lambda_squared'] for r in rows),
       max_imaginary_part_lambda_squared=max(r['max_absolute_imaginary_part_lambda_squared'] for r in rows))
    print(json.dumps(out,indent=2))
    (directory/'coupled_radial_modes_analysis.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
