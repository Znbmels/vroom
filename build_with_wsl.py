#!/usr/bin/env python3
"""
Build VROOM using WSL Ubuntu.
All output goes to a log file for debugging.
"""
import subprocess
import os
import sys

LOG_FILE = os.path.join(os.getcwd(), "wsl_build_log.txt")

def log(msg):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(str(msg) + "\n")
    print(msg)

def run_wsl(command):
    """Run a command in WSL Ubuntu as root and return output."""
    full_cmd = f'wsl -d Ubuntu --user root sh -c "{command}"'
    log(f"\n=== RUNNING: {full_cmd} ===")
    try:
        result = subprocess.run(
            full_cmd,
            shell=True,
            capture_output=True,
            text=True,
            timeout=7200
        )
        stdout = result.stdout.strip()
        stderr = result.stderr.strip()
        if stdout:
            log(f"[STDOUT]: {stdout}")
        if stderr:
            log(f"[STDERR]: {stderr}")
        log(f"[RETURN CODE]: {result.returncode}")
        return result.returncode == 0, stdout
    except subprocess.TimeoutExpired:
        log("[TIMEOUT] Command timed out!")
        return False, ""
    except Exception as e:
        log(f"[ERROR]: {str(e)}")
        return False, ""

def main():
    # Clean log
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
    
    log("=" * 601)
    log("BUILDING VROOM WITH WSL UBUNTU")
    log("=" * 602)
    
    # Step 1: Update package lists
    log("\n--- Step 1: Updating package lists ---")
    ok, _ = run_wsl("apt-get update")
    if not ok:
        log("FAILED to update packages!")
        return
    
    # Step 2: Install build dependencies
    log("\n--- Step 2: Installing build dependencies ---")
    ok, _ = run_wsl("apt-get install -y g++ make libasio-dev libssl-dev pkg-config")
    if not ok:
        log("FAILED to install build dependencies!")
        return
    
    # Step 3: Verify g++
    log("\n--- Step 3: Verifying g++ ---")
    ok, out = run_wsl("g++ --version")
    if not ok:
        log("g++ not found!")
        return
    log(f"g++ version: {out.split(chr(10))[0]}")
    
    # Step 4: Copy source code to WSL
    log("\n--- Step 4: Copying source to WSL ---")
    win_path = "C:/Users/Z.Mels/Desktop/vroom"
    ok, _ = run_wsl(f"""
        rm -rf /tmp/vroom-build &&
        mkdir -p /tmp/vroom-build &&
        cp -r /mnt/{win_path.replace(':','').replace('/','/mnt/').lower()}/* /tmp/vroom-build/ 2>/dev/null;
        ls /tmp/vroom-build/src/main.cpp
    """)
    
    # Step 5: Build
    log("\n--- Step 5: Building VROOM ---")
    ok, out = run_wsl("cd /tmp/vroom-build/src && make USE_ROUTING=false -j$(nproc)")
    if not ok:
        log("BUILD FAILED!")
        return
    
    # Step 6: Copy binary back
    log("\n--- Step 6: Copying binary back ---")
    bin_dir = os.path.join(os.getcwd(), "bin")
    os.makedirs(bin_dir, exist_ok=True)
    ok, _ = run_wsl(f"cp /tmp/vroom-build/bin/vroom /mnt/c/Users/Z.Mels/Desktop/vroom/bin/")
    
    # Step 7: Verify
    log("\n--- Step 7: Verification ---")
    bin_path = os.path.join(bin_dir, "vroom")
    if os.path.exists(bin_path):
        size = os.path.getsize(bin_path)
        log(f"Binary created successfully! Size: {size} bytes")
        
        # Try running it
        ok, out = run_wsl("/tmp/vroom-build/bin/vroom --help")
        if ok:
            log(f"vroom --help output:\n{out[:500]}")
    else:
        log("Binary not found!")

if __name__ == "__main__":
    main()