#!/usr/bin/env python3
"""R19–R24 exact regression controls; run via python3 -m unittest -v."""
import unittest
from fractions import Fraction
from soelve_r19_r20_causal_geometry import reconstruct,curvature
from soelve_r21_conformal_form_selection import main as r21
from soelve_r22_bianchi_not_maxwell import run as r22
from soelve_r23_symmetry_selection_no_go import run as r23
from soelve_r24_curvature_not_gravity import main as r24

class ChangeBeforeThingsR19to24(unittest.TestCase):
    def test_19_conformal_metric(self):
        r=reconstruct()
        self.assertEqual(r['constraint_rank'],9)
        self.assertEqual(r['train_null_probes'],10)
        self.assertEqual(r['heldout_null_probes'],4)
        self.assertTrue(r['physical_metric_recovered_exactly'])

    def test_20_curvature_from_density(self):
        r=curvature()
        self.assertEqual(r['curvature_at_x0'],'-2')
        self.assertEqual(r['curvature_at_x1'],'7/54')
        self.assertEqual(r['heldout_density_probes'],4)

    def test_21_conformal_form_alternatives(self):
        r=r21()
        self.assertEqual(r['all_tested'],39)
        self.assertEqual([tuple(z) for z in r['scale_independent_dimension_form_pairs']],
                         [(2,1),(4,2),(6,3),(8,4),(10,5)])

    def test_22_Bianchi_not_Maxwell(self):
        r=r22()
        self.assertTrue(r['Jacobi_Bianchi_all_zero'])
        self.assertEqual(r['source_free_Maxwell_divergence'],['0','0','2','0'])
        self.assertTrue(r['source_free_Maxwell_fails'])

    def test_23_no_equivariant_choice(self):
        r=r23()
        self.assertEqual(r['symmetry_fixed_single_law_choices'],0)
        self.assertEqual(r['constructed_full_event']['unique_images'],16)
        self.assertEqual(r['constructed_full_event']['cycle_sizes'],{1:12,2:2})

    def test_24_curvature_not_GR(self):
        r=r24()
        self.assertEqual(r['scalar_at_x0'],'-2')
        self.assertEqual(r['scalar_at_x1'],'7/54')
        self.assertIn('zero',r['Einstein_tensor'])
if __name__=='__main__':unittest.main()
