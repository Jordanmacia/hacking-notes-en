---
description: >-
  Validate NSClient++ configuration exposure and external script execution in
  authorized Windows environments.
icon: server
---

# NSClient++ Misconfiguration

NSClient++ can expose an administrative interface and execute external scripts. If the service runs as `NT AUTHORITY\\SYSTEM`, a configured script runs with the same context.

### Identify NSClient++

On ServMon, NSClient++ is installed in `C:\Program Files\NSClient++`.

![NSClient++ installation directory](<../../.gitbook/assets/image (1349).png>)

Confirm the service configuration and installed version.

```cmd
sc query nscp
sc qc nscp
nscp --version
```

![NSClient++ version output](<../../.gitbook/assets/image (1366).png>)

The NSClient++ web interface listens on port `8443`. On ServMon, it is bound to localhost.

### Access the local web interface

Display the configured web interface password from the local NSClient++ installation.

```cmd
nscp web -- password --display
```

![Displaying the NSClient++ web password](<../../.gitbook/assets/image (1351).png>)

Forward the local interface through the existing SSH session:

```bash
ssh -L 8443:127.0.0.1:8443 <USER>@<TARGET>
```

![NSClient++ service bound locally](<../../.gitbook/assets/image (1387).png>)

Open `https://127.0.0.1:8443` and authenticate with the recovered password.

![NSClient++ web interface](<../../.gitbook/assets/image (1408).png>)

### Enable external scripts

Under **Settings → Modules**, enable these modules:

* `CheckExternalScripts`
* `Scheduler`

![Enabled NSClient++ modules](<../../.gitbook/assets/image (1415).png>)

Create a harmless batch file on the target. It records the execution identity.

```bat
@echo off
whoami > C:\Windows\Temp\nsclient-check.txt
```

Under **Settings → External Scripts → Scripts**, register the script:

```
Section: /settings/external scripts/scripts/check
Key: command
Value: C:\Path\To\nsclient-check.bat
```

![External script configuration](<../../.gitbook/assets/image (1431).png>)

### Schedule and validate execution

Under **Settings → Scheduler → Schedules**, configure a schedule for the script.

```
Section: /settings/scheduler/schedules/check
Key: interval
Value: 1m
```

```
Section: /settings/scheduler/schedules/check
Key: command
Value: check
```

![Scheduled script interval](<../../.gitbook/assets/image (1441).png>)

![Scheduled script command](<../../.gitbook/assets/image (1463).png>)

Save the configuration and restart the service.

![Restarting the NSClient++ service](<../../.gitbook/assets/image (1461).png>)

After the schedule runs, verify the identity recorded by the script:

```cmd
type C:\Windows\Temp\nsclient-check.txt
```

If the output is `nt authority\system`, the configuration allows external scripts to run as SYSTEM.

![SYSTEM context obtained through the scheduled script](<../../.gitbook/assets/image (1469).png>)

### Remediation

* Upgrade NSClient++ and disable unused modules.
* Restrict the web interface and NRPE to trusted management networks.
* Store scripts in administrator-writable paths only.
* Run the service with the least-privileged account possible.
