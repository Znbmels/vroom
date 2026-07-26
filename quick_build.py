#!/usr/bin/env python3
"""Quick build of VROOM using WSL Ubuntu."""
import subprocess
import os
import sys
import time

LOG = os.path.join(os.getcwd(), "quick_build_log.txt")

def run(cmd, timeout=300):
    """Run a shell command and append output to log."""
    ts = time.strftime("%H:%M:%S")
    entry = f"\n[{ts}] $ {cmd}\n"
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=timeout)
        out = r.stdout[-2000:] if len(r.stdout) > 1999 else r.stdout
        err = r.stderr[-2000:] if len(r.stderr) > 2999 else r.stderr
        entry += out + err
        entry += f"\n[exit: {r.returncode}]"
    except subprocess.TimeoutExpired:
        entry += "[TIMEOUT]"
    except Exception as e:
        entry += f"[ERROR: {e}]"
    
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(entry)
    print(entry[-300:])

def main():
    if os.path.exists(LOG):
        os.remove(LOG)
    
    run("wsl -d Ubuntu --user root sh -c \"echo 'WSL OK'\"")
    
    run("wsl -d Ubuntu --user root sh -c \"apt-get update\"", timeout=480)
    
    run("wsl -d Ubuntu --user root sh -c \"apt-get install -y g++ make libasio-dev libssl-dev pkg-config\"", timeout=420)
    
    run("wsl -d Ubuntu --user root sh -c \"g++ --version\"")
    
    # Mount drive and copy
    run("wsl -d Ubuntu --user root sh -c \"mkdir -p /tmp/vb && cp -r /mnt/c/Users/Z.Mels/Desktop/vroom/src /tmp/vb/ && cp -r /mnt/c/Users/Z.Mels/Desktop/vroom/include /tmp/vb/\"")
    
    # Build
    run("wsl -d Ubuntu --user root sh -c \"cd /tmp/vb/src && make USE_ROUTING=false -j$(nproc)\"", timeout=600)
    
    # Copy back
    run("wsl -d Ubuntu --user root sh -c \"mkdir -p /mnt/c/Users/Z.Mels/Desktop/vroom/bin && cp /tmp/vb/bin/vroom /mnt/c/Users/Z.Mels/Desktop/vroom/bin/\"")
    
    # Verify
    bpath = os.path.join(os.getcwd(), "bin", "vroom")
    if os.path.exists(bpath):
        sz = os.path.getsize(bpath)
        run(f"echo Binary size: {sz} bytes")
    else:
        run("echo BINARY NOT FOUND")

if __name__ == "__main__":
    main()