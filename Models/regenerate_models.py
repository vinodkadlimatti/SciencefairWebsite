#!/usr/bin/env python3
"""
Simple test to check if we can run the model saving notebook cell
"""
import subprocess
import sys

print("Regenerating model files with correct Python version...")
print(f"Using Python: {sys.version}")

# Run the notebook cell that saves the models
cmd = [
    "/Users/vinodkadlimatti/Varad/Data_Science_2026/.venv/bin/python",
    "-m", "jupyter", "nbconvert",
    "--to", "script",
    "--execute",
    "--ExecutePreprocessor.kernel_name=python3",
    "Final_Model.ipynb"
]

try:
    result = subprocess.run(cmd, capture_output=True, text=True, cwd="/Users/vinodkadlimatti/Varad/Data_Science_2026/Models")
    print(result.stdout)
    if result.returncode != 0:
        print("Error:", result.stderr)
except Exception as e:
    print(f"Error: {e}")
