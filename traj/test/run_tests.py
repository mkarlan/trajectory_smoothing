#!/usr/bin/env python3
"""Test runner for trajectory_smoothing package"""
import sys
import importlib.util
import traceback
from pathlib import Path

# Get the test directory (where this script is located)
test_dir = Path(__file__).parent
test_files = [
    'test_traj_segment.py',
    'test_traj_segment_middle_points.py',
    'test_seven_segment_type3.py',
    'test_seven_segment_type4.py',
    'test_parameterize_path.py',
    'test_min_real_root_cubic_eq.py',
]

total_tests = 0
passed_tests = 0
failed_tests = 0
failed_test_details = []

for test_file in test_files:
    test_path = test_dir / test_file
    if not test_path.exists():
        print(f'⚠ {test_file}: File not found')
        continue

    print(f'\n{"="*60}')
    print(f'Running {test_file}...')
    print("="*60)

    # Load and run the test module
    spec = importlib.util.spec_from_file_location('test_module', test_path)
    test_module = importlib.util.module_from_spec(spec)
    sys.modules['test_module'] = test_module

    try:
        spec.loader.exec_module(test_module)

        # Find all test functions
        import inspect
        test_functions = [name for name, obj in inspect.getmembers(test_module)
                         if name.startswith('test_') and inspect.isfunction(obj)]

        print(f'\nFound {len(test_functions)} test functions')

        for test_func_name in sorted(test_functions):
            total_tests += 1
            try:
                test_func = getattr(test_module, test_func_name)
                test_func()
                passed_tests += 1
                print(f'  ✓ {test_func_name}')
            except AssertionError as e:
                failed_tests += 1
                failed_test_details.append((test_file, test_func_name, str(e)))
                print(f'  ✗ {test_func_name}: {e}')
            except Exception as e:
                failed_tests += 1
                failed_test_details.append((test_file, test_func_name, f'{type(e).__name__}: {e}'))
                print(f'  ✗ {test_func_name}: {type(e).__name__}: {e}')

    except Exception as e:
        print(f'✗ Error loading {test_file}: {e}')
        traceback.print_exc()

print(f'\n{"="*60}')
print('Test Summary:')
print(f'  Total:  {total_tests}')
print(f'  Passed: {passed_tests}')
print(f'  Failed: {failed_tests}')
if total_tests > 0:
    print(f'  Success rate: {passed_tests/total_tests*100:.1f}%')
else:
    print('  No tests found')
print("="*60)

if failed_test_details:
    print('\nFailed Tests:')
    for test_file, test_func, error in failed_test_details:
        print(f'  {test_file}::{test_func}')
        print(f'    {error}')

sys.exit(1 if failed_tests > 0 else 0)

