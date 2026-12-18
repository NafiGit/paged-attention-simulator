import unittest

import demo


class TestDemo(unittest.TestCase):
    def test_paged_admits_more(self):
        self.assertEqual(demo.admit(demo.LENGTHS, demo.contiguous_size), (4, 29, 35))
        self.assertEqual(demo.admit(demo.LENGTHS, demo.paged_size), (7, 44, 12))

    def test_external_fragmentation(self):
        result = demo.fragmentation()
        self.assertEqual((result["free"], result["largest_hole"]), (32, 16))
        self.assertFalse(result["contiguous_fits"])
        self.assertTrue(result["paged_fits"])


if __name__ == "__main__":
    unittest.main()
