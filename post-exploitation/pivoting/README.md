---
description: >-
  Pivoting and port forwarding notes for lateral movement through compromised
  hosts, Chisel tunnels, PowerShell pivoting, WinRM access, proxying, and
  internal service exposure.
icon: route
layout:
  width: default
  title:
    visible: true
  description:
    visible: false
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
---

# Pivoting

<table data-view="cards" data-full-width="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-check-to-slot" style="color:$primary;">:check-to-slot:</i></h3></td><td><h4>Windows Pivoting (PowerShell)</h4></td><td>PowerShell-based pivoting and traffic relay techniques.</td><td><a href="pivoting-windows-powershell.md">pivoting-windows-powershell.md</a></td></tr><tr><td><h3><i class="fa-check-to-slot" style="color:$primary;">:check-to-slot:</i></h3></td><td><h4>Port Forwarding Pivot (5985 WinRM)</h4></td><td>Chisel port forwarding to expose WinRM through a compromised host.</td><td><a href="pivoting-port-forwarding-5985-winrm.md">pivoting-port-forwarding-5985-winrm.md</a></td></tr></tbody></table>

{% hint style="info" %}
Pivoting uses a compromised host as a relay to reach internal systems or networks that are not directly accessible. It is useful for lateral movement, proxying, tunneling, and bypassing network access restrictions.
{% endhint %}
