import unittest
import numpy as np

from compare import BLOCKS, bootstrap, measure, pair_inputs


class ComparisonTest(unittest.TestCase):
    def test_error_transitions_and_brier(self):
        probabilities=np.array([.3,.7,.9])
        baseline=np.array([.7,.3,.9])
        truth=np.array([0,1,0])
        result=measure(probabilities,truth,baseline,[np.arange(3)])
        self.assertEqual(result["errors_reduced"],2)
        self.assertEqual(result["errors_increased"],0)
        self.assertAlmostEqual(result["accuracy"],2/3)
        self.assertLess(result["brier_delta_P0"],0)

    def test_insufficient_weeks(self):
        self.assertEqual(bootstrap([1,2,3,4],99),[])

    def test_no_future_bar_used_to_supply_missing_prefix(self):
        class Spot:
            VOL_MIN=60
        class Trajectory:
            LOOKBACK=5
        with_future={i:None for i in range(2,101)}
        self.assertIsNone(pair_inputs(with_future,100,60,Spot(),Trajectory(),None))

    def test_model_definitions(self):
        self.assertEqual(set(BLOCKS["P4"]),set(BLOCKS["P1"]+BLOCKS["P2"]))
        self.assertEqual(BLOCKS["P5"],BLOCKS["P4"]+BLOCKS["P3"])


if __name__=="__main__":
    unittest.main()
