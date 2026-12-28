# scripts/ensure-dsh-desktop-running.ps1 (pure ASCII)
# Host keepalive for DSH desktop native scheduler ONLY.
# - Never enables or touches any \ZP-* lane Windows tasks (those stay Disabled).
# - Never invokes dsh CLI / lane prompts directly (no double lane execution).
# - Only ensures the DeepSeek Harness.exe main process is alive so its native
#   DSH schedule engine can fire 12:05 / 18:07 / 18:17 / Fri 19:23 / Sat 20:17 on time.
# ASCII only (Windows PowerShell 5.1 safe).
$ErrorActionPreference = 'Stop'
$ExePath = "$env:LOCALAPPDATA\Programs\DeepSeek Harness\DeepSeek Harness.exe"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$LogDir = Join-Path $RepoRoot '.hermes\logs'
$LogFile = Join-Path $LogDir 'dsh-keepalive.log'

function Write-KeepaliveLog([string]$msg) {
    try {
        if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
        $line = "{0}`t{1}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $msg
        Add-Content -Path $LogFile -Value $line -Encoding UTF8
    } catch {}
}

$mainProcs = @(Get-CimInstance Win32_Process -Filter "Name='DeepSeek Harness.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and ($_.CommandLine -notmatch ' --') })

if ($mainProcs.Count -gt 0) {
    $pids = ($mainProcs | ForEach-Object { $_.ProcessId }) -join ','
    Write-KeepaliveLog "ACTION=ALREADY_RUNNING main_pid=$pids"
    Write-Host "DSH main process already running (pid=$pids). No action."
    exit 0
}

if (-not (Test-Path $ExePath)) {
    Write-KeepaliveLog "ACTION=ERROR exe_missing"
    Write-Error "DeepSeek Harness.exe not found at $ExePath"
    exit 1
}

Start-Process -FilePath $ExePath -WindowStyle Minimized
Start-Sleep -Seconds 3
$after = @(Get-CimInstance Win32_Process -Filter "Name='DeepSeek Harness.exe'" -ErrorAction SilentlyContinue |
    Where-Object { $_.CommandLine -and ($_.CommandLine -notmatch ' --') })
Write-KeepaliveLog ("ACTION=LAUNCHED new_main_count=" + $after.Count)
Write-Host "Launched DeepSeek Harness desktop minimized (main_count=" + $after.Count + ")."
exit 0
