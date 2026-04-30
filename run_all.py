"""Run the complete full-body ADC PBPK demo workflow."""
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
scripts = [
    root / "examples" / "run_full_body_simulation.py",
    root / "examples" / "run_sensitivity_analysis.py",
]
for script in scripts:
    print(f"\n▶ Running {script.relative_to(root)}")
    subprocess.check_call([sys.executable, str(script)])
print("\n✅ Complete. Check figures/ and outputs/.")
