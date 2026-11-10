"""Static negative fixture for public EphysAFM loadFile.py row selection.
Independent minimal reproduction of the cited pandas operations, NOT a test on real data.
"""
import unittest
import numpy as np
import pandas as pd


def mirror_parser_rows(rows):
    # Same pandas/numpy operations as GrandlLab/EphysAFM src/loadFile.py lines 34-44.
    df = pd.DataFrame(columns=['index', 'i'], data=rows)
    df = df.apply(pd.to_numeric)
    df = df.dropna(axis=0)
    n_sweeps = df['index'].tolist().count(0)
    df['sweep'] = np.repeat(np.arange(n_sweeps) + 1,
                            len(df)/(df['index'].tolist().count(1)))
    return df.reset_index(drop=True)


class SyntheticParserSelection(unittest.TestCase):
    def setUp(self):
        self.rows = [[0,10],[1,11],[2,12],[0,20],[1,21],[2,22]]

    def test_complete_sweeps(self):
        x = mirror_parser_rows(self.rows)
        self.assertEqual(x.sweep.tolist(), [1,1,1,2,2,2])
        self.assertEqual(len(x), 6)

    def test_balanced_missing_tail_silently_reduces_count(self):
        rows = [r.copy() for r in self.rows]
        rows[2][1] = None
        rows[5][1] = None
        x = mirror_parser_rows(rows)
        self.assertEqual(len(x), 4)
        self.assertEqual(x.sweep.tolist(), [1,1,2,2])
        self.assertEqual(x['index'].tolist(), [0,1,0,1])

    def test_one_missing_tail_changes_repeat_length_and_raises(self):
        rows = [r.copy() for r in self.rows]
        rows[2][1] = None
        with self.assertRaises(ValueError):
            mirror_parser_rows(rows)

    def test_missing_all_index_one_causes_zero_division(self):
        rows = [r.copy() for r in self.rows]
        rows[1][1] = None
        rows[4][1] = None
        with self.assertRaises(ZeroDivisionError):
            mirror_parser_rows(rows)


if __name__ == '__main__':
    unittest.main()
