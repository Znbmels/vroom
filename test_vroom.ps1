# Test VROOM binary
$vroomPath = ".\bin\vroom"

Write-Host "=== Testing VROOM Binary ===" -ForegroundColor Green

# Test 1: Help
Write-Host "`nTest 1: --help" -ForegroundColor Yellow
wsl -d Ubuntu bash -c "$vroomPath.Replace('\','/') --help" 2>&1

# Test 2: Example 2 (custom matrices, no routing needed)
Write-Host "`nTest 2: Optimize with custom matrices" -ForegroundColor Yellow
wsl -d Ubuntu bash -c "$vroomPath.Replace('\','/') -i /mnt/c/Users/Z.Mels/Desktop/vroom/docs/example_2.json" 2>&1

# Test 3: Version
Write-Host "`nTest 3: --version" -ForegroundColor Yellow
wsl -d Ubuntu bash -c "$vroomPath.Replace('\','/') --version" 2>&1

Write-Host "`n=== All tests complete ===" -ForegroundColor Green