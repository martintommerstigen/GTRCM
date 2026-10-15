"""Analyse the stored radial runs; a fitted decay is not an exact eigenmode."""
import json
from pathlib import Path
import numpy as np


def main():
    directory=Path(__file__).parent
    series=json.loads((directory/'radial_evolution_series.json').read_text())
    summaries=json.loads((directory/'radial_evolution_results.json').read_text())
    background=json.loads((directory/'einstein_qball_results.json').read_text())
    omega=next(x['omega'] for x in background if x.get('Q')==100 and x.get('check')=='larger_domain')
    out=[]
    for row in summaries:
        if row.get('check')!='difference_signal':continue
        dr=row['dr']
        times=np.array(row['peak_times']);peaks=np.array(row['peak_values'])
        mask=(times>=20)&(times<=90)&(peaks>0)
        slope,offset=np.polyfit(times[mask],np.log(peaks[mask]),1)
        fitted=np.exp(offset+slope*times[mask])
        item=dict(dr=dr,fit_window=[20,90],fitted_decay_rate=float(-slope),
          relative_rms_envelope_fit_error=float(np.sqrt(np.mean(((fitted-peaks[mask])/peaks[mask])**2))),
          angular_frequency_from_peak_times=row['angular_frequency_from_peaks'],
          excess_initial_mass=row['excess_initial_mass'],
          excess_outer_energy=row['excess_outer_mass_final'],
          excess_outer_charge=row['excess_outer_charge_final'],
          radiated_excitation_energy=row['outer_energy_minus_omega_charge'])
        item['excitation_energy_remaining_or_numerical_difference']=item['excess_initial_mass']-item['radiated_excitation_energy']
        item['background_phase_frequency']=omega
        item['amplitude_cycles_per_phase_cycle']=item['angular_frequency_from_peak_times']/omega
        item['phase_cycles_per_decay_efold']=omega/(2*np.pi*item['fitted_decay_rate'])
        item['amplitude_factor_per_phase_cycle']=float(np.exp(-2*np.pi*item['fitted_decay_rate']/omega))
        base=np.array(series[f'dr_{dr}_amplitude_0.0'])
        pert=np.array(series[f'dr_{dr}_amplitude_0.002'])
        item['snapshots']=[]
        for t in [0,20,40,60,80,100]:
            i=np.argmin(abs(base[:,0]-t))
            item['snapshots'].append(dict(time=float(base[i,0]),
                central_amplitude_difference=float(pert[i,1]-base[i,1]),
                excess_outer_energy=float((pert[i,3]-pert[i,8])-(base[i,3]-base[i,8])),
                excess_outer_charge=float((pert[i,4]-pert[i,10])-(base[i,4]-base[i,10]))))
        out.append(item)
    result=dict(runs=out,signal_convergence=summaries[-1])
    (directory/'radial_evolution_analysis.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
