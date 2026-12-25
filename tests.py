import subprocess
import sys
from pathlib import Path

test_files = sorted(Path(__file__).parent.glob("test_*.py"))
failed: list[str] = []

for test in test_files:
    print(f"====== {test.name} ======")
    result = subprocess.run([sys.executable, str(test)])
    if result.returncode != 0:
        failed.append(test.name)
    print()

if failed:
    print(f"Failed: {', '.join(failed)}")
    sys.exit(1)

print("All tests ran successfully")
