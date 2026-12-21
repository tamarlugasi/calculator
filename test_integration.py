import subprocess
import sys


def test_integration_add():
    result=subprocess.run(
        [sys.executable, "calculator.py", "add", "4","5"],
        check=False,
        capture_output=True,
        text=True,
    )
    
    assert result.returncode==0
    assert result.stdout.strip()=="9.0"
