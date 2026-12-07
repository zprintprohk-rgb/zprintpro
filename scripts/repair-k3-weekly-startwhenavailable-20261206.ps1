# Audit or repair StartWhenAvailable for ZP-k3-review and ZP-weekly-meta only.
# ASCII ONLY. Default is audit-only. No task is started by this script.
[CmdletBinding()]
param(
  [switch]$Apply,
  [string]$BackupRoot = 'F:\zprintpro-nextjs\.hermes\backups'
)

$ErrorActionPreference = 'Stop'
$TaskNames = @('ZP-k3-review', 'ZP-weekly-meta')
$LogDir = 'F:\zprintpro-nextjs\.hermes\logs'
$BeforePath = Join-Path $LogDir '2026-12-06-k3-weekly-startwhenavailable-before.json'
$AfterPath = Join-Path $LogDir '2026-12-06-k3-weekly-startwhenavailable-after.json'

function Test-IsAdministrator {
  $identity = [Security.Principal.WindowsIdentity]::GetCurrent()
  $principal = New-Object Security.Principal.WindowsPrincipal($identity)
  return $principal.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
}

function Get-TaskSnapshot([string]$Name) {
  $task = Get-ScheduledTask -TaskName $Name -ErrorAction Stop
  $info = $task | Get-ScheduledTaskInfo
  [pscustomobject]@{
    Name = $Name
    State = [string]$task.State
    RunAs = [string]$task.Principal.UserId
    RunLevel = [string]$task.Principal.RunLevel
    LogonType = [string]$task.Principal.LogonType
    StartWhenAvailable = [bool]$task.Settings.StartWhenAvailable
    WakeToRun = [bool]$task.Settings.WakeToRun
    RestartCount = [int]$task.Settings.RestartCount
    RestartInterval = [string]$task.Settings.RestartInterval
    MultipleInstances = [string]$task.Settings.MultipleInstances
    TriggerJson = ($task.Triggers | ConvertTo-Json -Depth 10 -Compress)
    ActionJson = ($task.Actions | ConvertTo-Json -Depth 10 -Compress)
    LastTaskResult = [int64]$info.LastTaskResult
    LastRunTime = [string]$info.LastRunTime
    NextRunTime = [string]$info.NextRunTime
  }
}

function Write-JsonFile([string]$Path, $Payload) {
  $Payload | ConvertTo-Json -Depth 8 | Set-Content -LiteralPath $Path -Encoding UTF8
}

New-Item -ItemType Directory -Force -Path $LogDir | Out-Null
$before = @($TaskNames | ForEach-Object { Get-TaskSnapshot $_ })
$beforePayload = [pscustomobject]@{
  audited_at = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz')
  mode = $(if ($Apply) { 'before_apply' } else { 'audit_only' })
  administrator = (Test-IsAdministrator)
  task_scope = $TaskNames
  tasks = $before
}
Write-JsonFile -Path $BeforePath -Payload $beforePayload
$before | Select-Object Name,LogonType,StartWhenAvailable,WakeToRun,LastTaskResult,NextRunTime | Format-Table -AutoSize

if (-not $Apply) {
  Write-Output 'AUDIT_ONLY: no task definition was changed.'
  exit 0
}

if (-not (Test-IsAdministrator)) {
  throw 'ADMIN_REQUIRED: audit was written; no task definition was changed.'
}

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$BackupDir = Join-Path $BackupRoot ('scheduler-k3-weekly-20261206-' + $stamp)
New-Item -ItemType Directory -Force -Path $BackupDir | Out-Null
foreach ($name in $TaskNames) {
  $xml = Export-ScheduledTask -TaskName $name -ErrorAction Stop
  $xml | Set-Content -LiteralPath (Join-Path $BackupDir ($name + '.xml')) -Encoding Unicode
}

foreach ($name in $TaskNames) {
  $task = Get-ScheduledTask -TaskName $name -ErrorAction Stop
  $settings = $task.Settings
  $settings.StartWhenAvailable = $true
  Set-ScheduledTask -TaskName $name -Settings $settings -ErrorAction Stop | Out-Null
}

$after = @($TaskNames | ForEach-Object { Get-TaskSnapshot $_ })
$drift = @()
$compareFields = @(
  'State','RunAs','RunLevel','LogonType','WakeToRun','RestartCount',
  'RestartInterval','MultipleInstances','TriggerJson','ActionJson'
)
foreach ($name in $TaskNames) {
  $old = $before | Where-Object { $_.Name -eq $name }
  $new = $after | Where-Object { $_.Name -eq $name }
  if (-not $new.StartWhenAvailable) {
    $drift += ($name + ': StartWhenAvailable is still false')
  }
  foreach ($field in $compareFields) {
    if ([string]$old.$field -cne [string]$new.$field) {
      $drift += ($name + ': unexpected drift in ' + $field)
    }
  }
}

$status = $(if ($drift.Count -eq 0) { 'CONFIG_DONE_PENDING_NATURAL_PROOF' } else { 'CONFIG_DRIFT' })
$afterPayload = [pscustomobject]@{
  audited_at = (Get-Date).ToString('yyyy-MM-dd HH:mm:ss zzz')
  status = $status
  backup_dir = $BackupDir
  drift = $drift
  natural_proof_required = @('run-context','wrapper','lane-runs.jsonl','same-day lane report')
  note = 'No task was manually started. LastTaskResult=0 alone is not natural-run proof.'
  tasks = $after
}
Write-JsonFile -Path $AfterPath -Payload $afterPayload
$after | Select-Object Name,LogonType,StartWhenAvailable,WakeToRun,LastTaskResult,NextRunTime | Format-Table -AutoSize
Write-Output ('STATUS=' + $status)
Write-Output ('BACKUP_DIR=' + $BackupDir)
if ($drift.Count -gt 0) {
  throw ('CONFIG_DRIFT: ' + ($drift -join '; '))
}
Write-Output 'CONFIG_DONE_PENDING_NATURAL_PROOF: wait for natural four-party evidence.'
exit 0
