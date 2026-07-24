---
description: Review Windows scheduled tasks for elevated run contexts, writable targets, weak scripts, and stale automation credentials.
icon: calendar-check
tags:
  - windows-scheduled-tasks
  - task-scheduler
  - windows-privilege-escalation
  - weak-permissions
layout:
  tags:
    visible: false
---

# Windows Scheduled Tasks

Scheduled tasks are useful privilege escalation targets when automation runs as a privileged account but executes a file, script, or command path that a lower-privileged user can modify.

## Enumeration

Start with the built-in task scheduler output:

```cmd
schtasks /query /fo LIST /v
```

PowerShell makes it easier to inspect task actions:

```powershell
Get-ScheduledTask |
  ForEach-Object {
    [PSCustomObject]@{
      TaskName = $_.TaskName
      TaskPath = $_.TaskPath
      State = $_.State
      Author = $_.Author
      Actions = ($_.Actions | ForEach-Object { $_.Execute + " " + $_.Arguments }) -join "; "
    }
  }
```

## What Makes a Task Interesting

Look for tasks where:

* The task runs as `SYSTEM`, an administrator, or a service account.
* The action points to a script or executable outside protected Windows paths.
* The target file or one of its parent directories is writable.
* Arguments contain credentials, network paths, tokens, or API keys.
* The task can be triggered manually, runs frequently, or will run at user logon.

## Check the Target Path

After identifying the executable or script used by the task, inspect permissions.

```cmd
icacls "C:\Path\To\task-script.ps1"
icacls "C:\Path\To"
```

```powershell
Get-Acl "C:\Path\To\task-script.ps1" | Format-List
```

Writable groups such as `Users`, `Authenticated Users`, or `Everyone` are suspicious when the task runs elevated.

## Validate Safely

Use a harmless marker first so you prove the execution context without breaking the scheduled workflow.

```powershell
'whoami > C:\Windows\Temp\task-check.txt' | Out-File -Encoding ASCII C:\Path\To\task-script.ps1
```

Trigger the task if your user has permission:

```cmd
schtasks /run /tn "\Task\Name"
type C:\Windows\Temp\task-check.txt
```

If you cannot trigger it manually, note the next run time:

```cmd
schtasks /query /tn "\Task\Name" /fo LIST /v
```

## Credential Clues

Tasks can expose secrets through command arguments or mapped network paths.

```cmd
schtasks /query /fo LIST /v | findstr /i "password user runas /ru /rp \\\\"
```

```powershell
Get-ScheduledTask |
  Select-Object -ExpandProperty Actions |
  Select-String -Pattern 'password|passwd|pwd|token|secret|\\\\'
```

## Cleanup

Restore the original target file after testing and remove temporary markers.

```cmd
del C:\Windows\Temp\task-check.txt
```

## Key Points

* The task account and target permissions are more important than the task name.
* A writable script is usually cleaner to validate than replacing a binary.
* Capture evidence: task name, run-as account, action path, ACL output, and trigger condition.
