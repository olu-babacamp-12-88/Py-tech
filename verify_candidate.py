import os
import subprocess
import sys
import unittest

# Check specific failing assertions, not merely a nonzero exit (which could be an import error).
os.environ['BENCHMARK_IMPL'] = 'benchmark.candidate'
suite = unittest.defaultTestLoader.discover('tests')
result = unittest.TextTestRunner(verbosity=2).run(suite)
expected = {'test_touching', 'test_nested', 'test_reversed', 'test_random_coverage', 'test_out_of_order', 'test_tie', 'test_sorted'}
actual = {test._testMethodName for test, _ in result.failures}
sys.exit(0 if actual == expected and not result.errors and result.testsRun == 12 else 1)
