---
description: >-
  Linux and Windows commands to enumerate running processes, inspect services,
  list local listening ports and active connections, and correlate sockets with
  process IDs.
icon: network-wired
---

# Processes and Network Connections Cheat Sheet: Linux and Windows

## Processes & Network Connections — Cheat Sheet

{% hint style="info" %}
Inspect processes and network sockets from the server itself. A listener bound to loopback is not directly reachable from other hosts. A listening socket does not prove external reachability: firewall rules, routing and namespaces also matter.
{% endhint %}

<details open>

<summary>Linux — Running Processes</summary>

{% code title="List all processes" overflow="wrap" %}
```bash
ps aux
```
{% endcode %}

{% code title="List processes with full command lines" overflow="wrap" %}
```bash
ps auxww
```
{% endcode %}

{% code title="List processes in full format" overflow="wrap" %}
```bash
ps -ef
```
{% endcode %}

{% code title="Show user, PID, parent PID and arguments" overflow="wrap" %}
```bash
ps -eo user,pid,ppid,args
```
{% endcode %}

{% code title="List processes owned by root" overflow="wrap" %}
```bash
ps -u root -f
```
{% endcode %}

{% code title="Inspect a specific PID" overflow="wrap" %}
```bash
ps -p 1234 -o user,pid,ppid,stat,etime,args
```
{% endcode %}

{% code title="List child processes" overflow="wrap" %}
```bash
ps --ppid 1234 -f
```
{% endcode %}

{% code title="Find processes by name" overflow="wrap" %}
```bash
pgrep -a -x nginx
```
{% endcode %}

{% code title="Find processes by command-line pattern" overflow="wrap" %}
```bash
pgrep -af nginx
```
{% endcode %}

{% code title="Display process hierarchy" overflow="wrap" %}
```bash
ps auxf
pstree -ap
```
{% endcode %}

{% code title="Sort by CPU usage" overflow="wrap" %}
```bash
ps aux --sort=-%cpu | head -n 11
```
{% endcode %}

{% code title="Sort by memory usage" overflow="wrap" %}
```bash
ps aux --sort=-%mem | head -n 11
```
{% endcode %}

{% code title="Monitor processes interactively" overflow="wrap" %}
```bash
top
# Optional alternative: htop
```
{% endcode %}

</details>

<details open>

<summary>Linux — Process Inspection</summary>

Access to `/proc` entries and other users' process metadata may be restricted.

{% code title="Resolve executable path" overflow="wrap" %}
```bash
readlink /proc/1234/exe
```
{% endcode %}

{% code title="Resolve working directory" overflow="wrap" %}
```bash
readlink /proc/1234/cwd
```
{% endcode %}

{% code title="Display command-line arguments" overflow="wrap" %}
```bash
tr '\0' '\n' < /proc/1234/cmdline
```
{% endcode %}

{% code title="Display process status" overflow="wrap" %}
```bash
cat /proc/1234/status
```
{% endcode %}

{% code title="List open file descriptors" overflow="wrap" %}
```bash
ls -l /proc/1234/fd
```
{% endcode %}

{% code title="List open files by PID" overflow="wrap" %}
```bash
lsof -p 1234
```
{% endcode %}

{% code title="Identify processes using a file" overflow="wrap" %}
```bash
lsof /path/to/file
```
{% endcode %}

{% code title="Display memory mappings" overflow="wrap" %}
```bash
cat /proc/1234/maps
```
{% endcode %}

</details>

<details open>

<summary>Linux — Services</summary>

{% code title="List running systemd services" overflow="wrap" %}
```bash
systemctl list-units --type=service --state=running
```
{% endcode %}

{% code title="List installed service units" overflow="wrap" %}
```bash
systemctl list-unit-files --type=service
```
{% endcode %}

{% code title="Inspect service status" overflow="wrap" %}
```bash
systemctl status nginx.service --no-pager
```
{% endcode %}

{% code title="Display service unit configuration" overflow="wrap" %}
```bash
systemctl cat nginx.service
```
{% endcode %}

{% code title="Show service main PID and executable" overflow="wrap" %}
```bash
systemctl show nginx.service -p MainPID -p ExecStart
```
{% endcode %}

{% code title="List SysV services (where supported)" overflow="wrap" %}
```bash
service --status-all
```
{% endcode %}

</details>

<details open>

<summary>Linux — Listening Ports &#x26; Connections (ss)</summary>

`ss` is the preferred modern Linux tool. Process names and PIDs may be missing without sufficient privileges. UDP has no TCP-style LISTEN state.

{% code title="List listening TCP and UDP sockets" overflow="wrap" %}
```bash
ss -tuln
```
{% endcode %}

{% code title="List listening sockets with process information" overflow="wrap" %}
```bash
ss -tulnp
```
{% endcode %}

{% code title="List all TCP and UDP sockets" overflow="wrap" %}
```bash
ss -tunap
```
{% endcode %}

{% code title="List listening TCP sockets" overflow="wrap" %}
```bash
ss -tlnp
```
{% endcode %}

{% code title="List UDP listening endpoints" overflow="wrap" %}
```bash
ss -ulnp
```
{% endcode %}

{% code title="List established TCP connections" overflow="wrap" %}
```bash
ss -tnp state established
```
{% endcode %}

{% code title="List IPv4 or IPv6 listeners" overflow="wrap" %}
```bash
ss -4 -tulnp
ss -6 -tulnp
```
{% endcode %}

{% code title="Find a specific local port" overflow="wrap" %}
```bash
ss -tulnp 'sport = :8080'
```
{% endcode %}

{% code title="Find connections to a remote port" overflow="wrap" %}
```bash
ss -tnp 'dport = :443'
```
{% endcode %}

{% code title="List loopback listeners (IPv4 127/8 and IPv6 ::1)" overflow="wrap" %}
```bash
ss -H -tulnp | awk '$5 ~ /^127\./ || $5 ~ /^\[::1\]:/'
```
{% endcode %}

{% code title="Filter by process name" overflow="wrap" %}
```bash
ss -tunap | grep -F 'nginx'
```
{% endcode %}

{% code title="List UNIX domain sockets" overflow="wrap" %}
```bash
ss -xap
```
{% endcode %}

{% code title="Display socket summary" overflow="wrap" %}
```bash
ss -s
```
{% endcode %}

{% code title="Refresh listening sockets every second" overflow="wrap" %}
```bash
watch -n 1 'ss -tulnp'
```
{% endcode %}

</details>

<details open>

<summary>Linux — Alternative Socket Tools</summary>

`netstat`, `lsof` and `fuser` may not be installed on minimal systems.

{% code title="List listening ports using legacy netstat" overflow="wrap" %}
```bash
netstat -tulnp
```
{% endcode %}

{% code title="List all TCP or UDP sockets" overflow="wrap" %}
```bash
netstat -antp
netstat -anup
```
{% endcode %}

{% code title="List listening TCP sockets with lsof" overflow="wrap" %}
```bash
lsof -nP -iTCP -sTCP:LISTEN
```
{% endcode %}

{% code title="List UDP sockets" overflow="wrap" %}
```bash
lsof -nP -iUDP
```
{% endcode %}

{% code title="Identify processes using a port" overflow="wrap" %}
```bash
lsof -nP -i :8080
```
{% endcode %}

{% code title="Identify processes using a TCP port" overflow="wrap" %}
```bash
fuser -v 8080/tcp
```
{% endcode %}

</details>

<details open>

<summary>Windows CMD — Processes &#x26; Services</summary>

{% code title="List all processes" overflow="wrap" %}
```batch
tasklist
```
{% endcode %}

{% code title="Display detailed process information" overflow="wrap" %}
```batch
tasklist /v
```
{% endcode %}

{% code title="Filter by process ID" overflow="wrap" %}
```batch
tasklist /fi "PID eq 1234"
```
{% endcode %}

{% code title="Filter by executable name" overflow="wrap" %}
```batch
tasklist /fi "IMAGENAME eq nginx.exe"
```
{% endcode %}

{% code title="List processes with hosted services" overflow="wrap" %}
```batch
tasklist /svc
```
{% endcode %}

{% code title="List loaded modules" overflow="wrap" %}
```batch
tasklist /m
```
{% endcode %}

{% code title="List active services" overflow="wrap" %}
```batch
sc.exe query
```
{% endcode %}

{% code title="List all services" overflow="wrap" %}
```batch
sc.exe query state= all
```
{% endcode %}

{% code title="Inspect service configuration" overflow="wrap" %}
```batch
sc.exe qc Spooler
```
{% endcode %}

{% code title="Inspect service status and PID" overflow="wrap" %}
```batch
sc.exe queryex Spooler
```
{% endcode %}

</details>

<details open>

<summary>Windows CMD — Listening Ports &#x26; Connections</summary>

Use the Local Address column to identify the server-side bind address. State names in text output can depend on system language.

{% code title="List connections, listening ports and process IDs" overflow="wrap" %}
```batch
netstat -ano
```
{% endcode %}

{% code title="List listening TCP ports" overflow="wrap" %}
```batch
netstat -ano | findstr LISTENING
```
{% endcode %}

{% code title="List established TCP connections" overflow="wrap" %}
```batch
netstat -ano | findstr ESTABLISHED
```
{% endcode %}

{% code title="List TCP or UDP sockets" overflow="wrap" %}
```batch
netstat -ano -p tcp
netstat -ano -p udp
```
{% endcode %}

{% code title="Find local or remote port 8080 (inspect the relevant column)" overflow="wrap" %}
```batch
netstat -ano | findstr /c:":8080 "
```
{% endcode %}

{% code title="Find loopback TCP listeners" overflow="wrap" %}
```batch
netstat -ano | findstr LISTENING | findstr /c:"127.0.0.1:" /c:"[::1]:"
```
{% endcode %}

{% code title="Display associated executables (administrator may be required)" overflow="wrap" %}
```batch
netstat -abno
```
{% endcode %}

{% code title="Refresh socket output every five seconds" overflow="wrap" %}
```batch
netstat -ano 5
```
{% endcode %}

{% code title="Identify a process by PID" overflow="wrap" %}
```batch
tasklist /fi "PID eq 1234"
```
{% endcode %}

{% code title="Identify services hosted by a PID" overflow="wrap" %}
```batch
tasklist /svc /fi "PID eq 1234"
```
{% endcode %}

</details>

<details open>

<summary>Windows PowerShell — Processes &#x26; Services</summary>

{% code title="List running processes" overflow="wrap" %}
```powershell
Get-Process
```
{% endcode %}

{% code title="Filter by name or PID" overflow="wrap" %}
```powershell
Get-Process -Name notepad
Get-Process -Id 1234
```
{% endcode %}

{% code title="Display executable paths" overflow="wrap" %}
```powershell
Get-Process | Select-Object Id, ProcessName, Path
```
{% endcode %}

{% code title="Display process owners (elevation may be required)" overflow="wrap" %}
```powershell
Get-Process -IncludeUserName
```
{% endcode %}

{% code title="Display process command lines and parent PIDs" overflow="wrap" %}
```powershell
Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name, ExecutablePath, CommandLine
```
{% endcode %}

{% code title="Find child processes" overflow="wrap" %}
```powershell
Get-CimInstance Win32_Process -Filter 'ParentProcessId = 1234'
```
{% endcode %}

{% code title="Sort processes by total CPU time" overflow="wrap" %}
```powershell
Get-Process | Sort-Object CPU -Descending | Select-Object -First 10
```
{% endcode %}

{% code title="Sort processes by working set" overflow="wrap" %}
```powershell
Get-Process | Sort-Object WorkingSet64 -Descending | Select-Object -First 10
```
{% endcode %}

{% code title="List running services" overflow="wrap" %}
```powershell
Get-Service | Where-Object Status -eq Running
```
{% endcode %}

{% code title="Inspect service executable, account and PID" overflow="wrap" %}
```powershell
Get-CimInstance Win32_Service | Select-Object Name, State, StartName, PathName, ProcessId
```
{% endcode %}

{% code title="Find services associated with a PID" overflow="wrap" %}
```powershell
Get-CimInstance Win32_Service -Filter 'ProcessId = 1234'
```
{% endcode %}

</details>

<details open>

<summary>Windows PowerShell — Listening Ports &#x26; Connections</summary>

NetTCPIP cmdlets are available on modern Windows versions. A process may exit between socket enumeration and PID lookup.

{% code title="List TCP connections" overflow="wrap" %}
```powershell
Get-NetTCPConnection
```
{% endcode %}

{% code title="List listening TCP ports" overflow="wrap" %}
```powershell
Get-NetTCPConnection -State Listen
```
{% endcode %}

{% code title="List established TCP connections" overflow="wrap" %}
```powershell
Get-NetTCPConnection -State Established
```
{% endcode %}

{% code title="List UDP endpoints" overflow="wrap" %}
```powershell
Get-NetUDPEndpoint
```
{% endcode %}

{% code title="Filter by local port" overflow="wrap" %}
```powershell
Get-NetTCPConnection -LocalPort 8080
Get-NetUDPEndpoint -LocalPort 8080
```
{% endcode %}

{% code title="Filter by remote port or address" overflow="wrap" %}
```powershell
Get-NetTCPConnection -RemotePort 443
Get-NetTCPConnection -RemoteAddress 192.0.2.10
```
{% endcode %}

{% code title="List loopback TCP listeners" overflow="wrap" %}
```powershell
Get-NetTCPConnection -State Listen | Where-Object { $_.LocalAddress -like '127.*' -or $_.LocalAddress -eq '::1' }
```
{% endcode %}

{% code title="List loopback UDP endpoints" overflow="wrap" %}
```powershell
Get-NetUDPEndpoint | Where-Object { $_.LocalAddress -like '127.*' -or $_.LocalAddress -eq '::1' }
```
{% endcode %}

{% code title="Find sockets owned by a PID" overflow="wrap" %}
```powershell
Get-NetTCPConnection -OwningProcess 1234
Get-NetUDPEndpoint -OwningProcess 1234
```
{% endcode %}

{% code title="Identify the process listening on a port" overflow="wrap" %}
```powershell
Get-NetTCPConnection -LocalPort 8080 -State Listen | ForEach-Object { Get-Process -Id $_.OwningProcess }
```
{% endcode %}

{% code title="Display TCP listeners with process names" overflow="wrap" %}
```powershell
Get-NetTCPConnection -State Listen | Select-Object LocalAddress, LocalPort, OwningProcess, @{Name='Process';Expression={(Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue).ProcessName}}
```
{% endcode %}

{% code title="Test local TCP connectivity" overflow="wrap" %}
```powershell
Test-NetConnection 127.0.0.1 -Port 8080
```
{% endcode %}

</details>

<details open>

<summary>Interpreting Local Bind Addresses</summary>

| Address                     | Meaning                                                       |
| --------------------------- | ------------------------------------------------------------- |
| `127.0.0.1` / `127.0.0.0/8` | IPv4 loopback                                                 |
| `::1`                       | IPv6 loopback                                                 |
| `0.0.0.0`                   | All IPv4 interfaces                                           |
| `::`                        | All IPv6 interfaces; IPv4 behavior depends on socket settings |
| Specific interface address  | Bound to that local address                                   |

For remote port discovery, see [Nmap](../nmap.md). For protocol-specific commands, see [Ports and Services](../../ports-and-services/).

</details>

## References

* [Linux ps manual](https://man7.org/linux/man-pages/man1/ps.1.html)
* [Linux ss manual](https://man7.org/linux/man-pages/man8/ss.8.html)
* [Microsoft Tasklist](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/tasklist)
* [Microsoft Netstat](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netstat)
* [Microsoft Get-Process](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-process)
* [Microsoft Get-NetTCPConnection](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-nettcpconnection)
* [Microsoft Get-NetUDPEndpoint](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netudpendpoint)
