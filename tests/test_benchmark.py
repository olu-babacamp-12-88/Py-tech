import importlib
import os
import random
import unittest

impl = importlib.import_module(os.environ.get('BENCHMARK_IMPL', 'benchmark.solution'))

class Intervals(unittest.TestCase):
    def test_empty(self): self.assertEqual(impl.merge_intervals([]), [])
    def test_touching(self): self.assertEqual(impl.merge_intervals([(1, 2), (2, 3)]), [(1, 3)])
    def test_nested(self): self.assertEqual(impl.merge_intervals([(1, 9), (2, 3)]), [(1, 9)])
    def test_unsorted(self): self.assertEqual(impl.merge_intervals([(5, 6), (-2, 0)]), [(-2, 0), (5, 6)])
    def test_reversed(self):
        with self.assertRaises(ValueError): impl.merge_intervals([(3, 1)])
    def test_input_unchanged(self):
        data = [(5, 6), (1, 3)]
        impl.merge_intervals(data)
        self.assertEqual(data, [(5, 6), (1, 3)])
    def test_random_coverage(self):
        rng = random.Random(42)
        for _ in range(100):
            data = [tuple(sorted((rng.randrange(-10, 11), rng.randrange(-10, 11)))) for _ in range(10)]
            result = impl.merge_intervals(data)
            coverage = lambda xs: {n for a,b in xs for n in range(a,b+1)}
            self.assertEqual(coverage(data), coverage(result))
            self.assertTrue(all(a[1] < b[0] for a,b in zip(result,result[1:])))

class Events(unittest.TestCase):
    def test_empty(self): self.assertEqual(impl.deduplicate_events([]), [])
    def test_out_of_order(self): self.assertEqual(impl.deduplicate_events([('a', 5, 'new'), ('a', 2, 'old')]), [('a', 5, 'new')])
    def test_tie(self): self.assertEqual(impl.deduplicate_events([('a', 5, 'first'), ('a', 5, 'second')]), [('a', 5, 'first')])
    def test_sorted(self): self.assertEqual(impl.deduplicate_events([('z', 1, 0), ('a', 1, 0)]), [('a', 1, 0), ('z', 1, 0)])
    def test_newer(self): self.assertEqual(impl.deduplicate_events([('a', 1, 0), ('a', 2, 1)]), [('a', 2, 1)])
