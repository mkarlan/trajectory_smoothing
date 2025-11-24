#!/usr/bin/env python3
"""Script to run all example scripts in the scripts directory"""
import sys
import subprocess
from pathlib import Path

# Get the scripts directory (where this script is located)
scripts_dir = Path(__file__).parent

# List of example scripts to run (excluding this script and non-Python files)
example_scripts = [
    'example_toppra_s_variable.py',
    'example_toppra_time_domain.py',
    'parameterize_path_example.py',
    'seven_segment_example.py',
    'synchronized_segment_example.py',
    'synchronized_traj_example.py',
    'traj_segment_example.py',
]

total_scripts = 0
passed_scripts = 0
failed_scripts = 0
failed_script_details = []

for script_name in example_scripts:
    script_path = scripts_dir / script_name
    if not script_path.exists():
        print(f'⚠ {script_name}: File not found')
        continue

    print(f'\n{"="*60}')
    print(f'Running {script_name}...')
    print("="*60)

    total_scripts += 1
    try:
        # Run the script and capture output
        result = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=scripts_dir.parent.parent,  # Run from project root
            capture_output=True,
            text=True,
            timeout=300  # 5 minute timeout per script
        )

        if result.returncode == 0:
            passed_scripts += 1
            print(f'✓ {script_name} completed successfully')
            # Print any warnings or important output (but not everything to keep it clean)
            if result.stderr:
                # Only show stderr if it contains warnings or errors
                stderr_lines = result.stderr.strip().split('\n')
                for line in stderr_lines:
                    if 'Warning' in line or 'Error' in line or 'Traceback' in line:
                        print(f'  {line}')
        else:
            failed_scripts += 1
            failed_script_details.append((script_name, result.stderr or result.stdout))
            print(f'✗ {script_name} failed with exit code {result.returncode}')
            if result.stderr:
                print(f'  Error: {result.stderr[:500]}')  # Limit error output

    except subprocess.TimeoutExpired:
        failed_scripts += 1
        failed_script_details.append((script_name, 'Script timed out after 5 minutes'))
        print(f'✗ {script_name} timed out')
    except Exception as e:
        failed_scripts += 1
        failed_script_details.append((script_name, str(e)))
        print(f'✗ {script_name} error: {e}')

print(f'\n{"="*60}')
print('Summary:')
print(f'  Total:  {total_scripts}')
print(f'  Passed: {passed_scripts}')
print(f'  Failed: {failed_scripts}')
if total_scripts > 0:
    print(f'  Success rate: {passed_scripts/total_scripts*100:.1f}%')
else:
    print('  No scripts found')
print("="*60)

if failed_script_details:
    print('\nFailed Scripts:')
    for script_name, error in failed_script_details:
        print(f'  {script_name}')
        print(f'    {error[:200]}...' if len(error) > 200 else f'    {error}')

sys.exit(1 if failed_scripts > 0 else 0)

