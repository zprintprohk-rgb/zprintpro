# Optional elevated registration: 11:50 and 17:50 host-app keepalive (pure ASCII).
# Run with PowerShell "Run as Administrator". Does NOT touch any \ZP-* lane tasks.
$ErrorActionPreference = 'Stop'
$action = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument '-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "F:\zprintpro-nextjs\scripts\ensure-dsh-desktop-running.ps1"'
$t1 = New-ScheduledTaskTrigger -Daily -At '11:50'
$t2 = New-ScheduledTaskTrigger -Daily -At '17:50'
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -MultipleInstances IgnoreNew
$principal = New-ScheduledTaskPrincipal -UserId $env:USERNAME -LogonType Interactive -RunLevel Limited
Register-ScheduledTask -TaskName 'ZP-DSH-Desktop-Keepalive' -Action $action -Trigger @($t1,$t2) -Settings $settings -Principal $principal -Force | Out-Null
$info = Get-ScheduledTask -TaskName 'ZP-DSH-Desktop-Keepalive'
Write-Output ("KEEPALIVE_STATE=" + $info.State + " TRIGGERS=" + $info.Triggers.Count)
