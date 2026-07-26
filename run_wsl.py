#!/usr/bin/env python3
import subprocess
import sys

def run_cmd(cmd):
    """Run a command and return its output."""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=3600
        )
        return result.stdout + result.stderr
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python run_wsl.py <command>")
        sys.exit(1)
    
    cmd = " ".join(sys.argv[1:])
    output = run_cmd(f"wsl -d Ubuntu --user root sh -c '{cmd}'")
    print(output)