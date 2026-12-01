# Switch ZP trigger layer from Windows Task Scheduler to DSH safely.
# ASCII ONLY. Default is audit only. Use -Apply to disable Windows tasks after DSH tasks are verified.
# Use -Rollback to re-enable Windows tasks. This script never deletes tasks.
[CmdletBinding()]
param(
  [switch]$Apply,
  [switch]$Rollback,
  [string]$BackupDir = 'F:\zprintpro-nextjs\.hermes\backups\trigger-switch-dsh-20261201'
)

$ErrorActionPreference = 'Stop'
$Tasks = @('ZP-k3-review','ZP-cron-watchdog','ZP-daily-content','ZP-weekly-meta','ZP-blog-deepfix')
$AuditPath = 'F:\zprintpro-nextjs\.hermes\logs\trigger-switch-dsh-20261201-audit.json'

function Test-IsAdministrator {
  $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
  $principal = New-Object Security.Principal.WindowsPrincipal($identity)
  return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

function Get-Row([string]$Name) {
  $task = Get-ScheduledTask -TaskName $Name -ErrorAction Stop
  $info = $task | Get-ScheduledTaskInfo
  [pscustomobject]@{
    Name = $Name
    State = [string]$task.State
    LogonType = [string]$task.Principal.LogonType
    LastResult = [int64]$info.LastTaskResult
    LastRun = [string]$info.LastRunTime
    NextRun = [string]$info.NextRunTime
  }
}

$before = @($Tasks | ForEach-Object { Get-Row $_ })
$before | Format-Table -AutoSize

if (-not $Apply -and -not $Rollback) {
  Write-Output 'AUDIT ONLY. No task was changed.'
  Write-Output 'Use -Apply to disable Windows tasks after DSH natural-run verification, or -Rollback to re-enable them.'
  exit 0
}

if (-not (Test-IsAdministrator)) {
  throw 'Administrator elevation is required. Audit completed; no task definition was changed.'
}

New-Item -ItemType Directory -Force -Path $BackupDir | Out-Null
foreach ($name in $Tasks) {
  $xml = Export-ScheduledTask -TaskName $name -ErrorAction Stop
  $xml | Set-Content -LiteralPath (Join-Path $BackupDir ($name + '.xml')) -Encoding Unicode
}
Write-Output "Backup written to $BackupDir (one XML per task)."

if ($Apply) {
  foreach ($name in $Tasks) {
    Disable-ScheduledTask -TaskName $name -ErrorAction Stop | Out-Null
  }
  Write-Output 'Windows tasks disabled (not deleted). DSH is now expected to be the trigger layer.'
}

if ($Rollback) {
  foreach ($name in $Tasks) {
    Enable-ScheduledTask -TaskName $name -ErrorAction Stop | Out-Null
  }
  Write-Output 'Windows tasks re-enabled.'
}

$after = @($Tasks | ForEach-Object { Get-Row $_ })
$after | Format-Table -AutoSize

$audit = [pscustomobject]@{
  audited_at = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz')
  apply = [bool]$Apply
  rollback = [bool]$Rollback
  backup_dir = $BackupDir
  note = 'Disable is not delete. Re-enable with -Rollback if DSH natural-run evidence is incomplete.'
  before = $before
  after = $after
}
$logDir = Split-Path -Parent $AuditPath
New-Item -ItemType Directory -Force -Path $logDir | Out-Null
$audit | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $AuditPath -Encoding UTF8
Write-Output "Audit written to $AuditPath"
exit 0
