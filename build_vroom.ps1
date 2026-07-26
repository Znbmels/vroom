# Build VROOM using WSL Ubuntu
$logFile = Join-Path $PWD "build_log.txt"

# Step 1: Install build deps
Write-Host "Step 1: Installing build dependencies..."
wsl -d Ubuntu --user root sh -c "apt-get update && apt-get install -y g++ make libasio-dev libssl-dev pkg-config" 2>&1 | Tee-Object -FilePath $logFile -Append

# Step 2: Copy source to WSL and build
Write-Host "Step 2: Building VROOM..."
wsl -d Ubuntu --user root sh -c "
  mkdir -p /tmp/vroom-build &&
  cp -r /mnt/c/Users/Z.Mels/Desktop/vroom/* /tmp/vroom-build/ 2>/dev/null;
  cp -r /mnt/c/Users/Z.Mels/Desktop/vroom/.clang* /tmp/vroom-build/ 2>/dev/null;
  cp -r /mnt/c/Users/Z.Mels/Desktop/vroom/.git* /tmp/vroom-build/ 2>/dev/null;
  cd /tmp/vroom-build/src &&
  make USE_ROUTING=false -j\$(nproc) 2>&1
" 2>&1 | Tee-Object -FilePath $logFile -Append

# Step 3: Copy binary back
Write-Host "Step 3: Copying binary back..."
wsl -d Ubuntu sh -c "cp /tmp/vroom-build/bin/vroom /mnt/c/Users/Z.Mels/Desktop/vroom/bin/" 2>&1 | Tee-Object -FilePath $logFile -Append

Write-Host "Done!"