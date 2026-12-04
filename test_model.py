import unittest
from model import *

class ModelTest(unittest.TestCase):
    def test_reference(self):
        self.assertEqual(link_cycles(65,16,3),8)

if __name__ == "__main__": unittest.main()
