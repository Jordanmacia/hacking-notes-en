---
title: Windows Privilege Escalation
description: >-
  Windows privilege leads involving tokens, service paths, ACLs, scheduled tasks and installer policy.
icon: skull
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Windows Privilege Escalation

{% hint style="info" %}
**What is Windows Privilege Escalation?**

Windows privilege escalation depends on the current token and the permissions attached to services, files, registry keys and tasks. A suspicious service path or privilege name is a lead; exploitation also requires the matching write access, token state or service behavior.
{% endhint %}

PowerShell and native Windows commands inspect the current machine. Replace service and directory placeholders before checking the associated ACLs.

<details open>

<summary>Token & System Context</summary>

{% code title="Inspect current identity, groups and privileges" overflow="wrap" %}
```powershell
whoami /all
```
{% endcode %}

{% code title="Inspect active logon identity details" overflow="wrap" %}
```powershell
whoami /user
whoami /groups
whoami /priv
```
{% endcode %}

{% code title="Inspect Windows build information" overflow="wrap" %}
```powershell
Get-ComputerInfo | Select-Object WindowsProductName,WindowsVersion,OsBuildNumber
```
{% endcode %}

</details>

<details open>

<summary>Service & File Permissions</summary>

{% code title="List service executable paths and accounts" overflow="wrap" %}
```powershell
Get-CimInstance Win32_Service | Select-Object Name,StartName,State,PathName
```
{% endcode %}

{% code title="Read the service configuration and service security descriptor" overflow="wrap" %}
```powershell
sc.exe qc DemoService
sc.exe sdshow DemoService
```
{% endcode %}

{% code title="Inspect executable-directory ACLs" overflow="wrap" %}
```powershell
icacls 'C:\Program Files\Demo'
```
{% endcode %}

{% code title="Inspect a service registry key's permissions" overflow="wrap" %}
```powershell
Get-Acl 'HKLM:\SYSTEM\CurrentControlSet\Services\DemoService' | Format-List
```
{% endcode %}

</details>

<details open>

<summary>Tasks & Installer Policy</summary>

{% code title="Inspect scheduled task actions and principals" overflow="wrap" %}
```powershell
Get-ScheduledTask | Select-Object TaskName,TaskPath,Actions,Principal
```
{% endcode %}

{% code title="Inspect machine-wide elevated installer policy" overflow="wrap" %}
```powershell
reg.exe query HKLM\SOFTWARE\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
```
{% endcode %}

{% code title="Inspect per-user elevated installer policy" overflow="wrap" %}
```powershell
reg.exe query HKCU\SOFTWARE\Policies\Microsoft\Windows\Installer /v AlwaysInstallElevated
```
{% endcode %}

{% code title="Inspect listening sockets and owning process IDs" overflow="wrap" %}
```powershell
Get-NetTCPConnection -State Listen | Select-Object LocalAddress,LocalPort,OwningProcess
```
{% endcode %}

</details>
