"""
HOW TO run this test:

From the command line:
    execute
    $ python -m unittest -v validation2.py

    You may need to execute python3 (or python3.exe on Windows)

From PyCharm:
    1) under menu item "Run" select "Run" to run validation2 once
    2) under menu item "Run" select "Edit configuration"
    3) in the "Parameters" field, enter -v
    4) run again in PyCharm
"""

import unittest
import numpy as np
from plateelement import *

class TestPlateElement(unittest.TestCase):

    def setUp(self):
        # define sample values
        f = open('examples.csv','r')

        # you need to read and organize the test cases
        self.tests = []
        for line in f:
            if not line.strip():                                   # skip blank lines
                continue

            v = [float(x) for x in line.split(',')]                # all 20 numbers of this line
            if len(v) != 20:
                raise ValueError(f'expected 20 numbers per line in examples.csv, found {len(v)}')

            x1 = np.array(v[0:2])                                  # node coordinates
            x2 = np.array(v[2:4])
            x3 = np.array(v[4:6])
            params = dict(E=v[6], nu=v[7])            # PlateElement needs a dictionary here
            U1 = np.array(v[8:10])                                 # nodal displacements
            U2 = np.array(v[10:12])
            U3 = np.array(v[12:14])
            F1 = np.array(v[14:16])                                # expected nodal forces
            F2 = np.array(v[16:18])
            F3 = np.array(v[18:20])

            element = PlateElement(x1, x2, x3, params)
            element.setDisp(U1, U2, U3)
            self.tests.append([element, F1, F2, F3])

        f.close()

    def compare(self, actual, expected, example):
        """assertAlmostEqual compares single numbers, the x and y component one by one"""
        for k, (a, e) in enumerate(zip(actual, expected)):
            self.assertAlmostEqual(a, e, places=6,
                                   msg=f'example {example}, component {"xy"[k]}: got {a}, expected {e}')
    def test_F1(self):
        for i, (element, F1, F2, F3) in enumerate(self.tests):
            with self.subTest(example=i + 1):                      # failed example does not stop the others
                self.compare(element.getF1(), F1, i + 1)

    def test_F2(self):
        for i, (element, F1, F2, F3) in enumerate(self.tests):
            with self.subTest(example=i + 1):
                self.compare(element.getF2(), F2, i + 1)

    def test_F3(self):
        for i, (element, F1, F2, F3) in enumerate(self.tests):
            with self.subTest(example=i + 1):
                self.compare(element.getF3(), F3, i + 1)

if __name__ == '__main__':
    unittest.main()