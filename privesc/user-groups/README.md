---
description: >-
  Linux local group privilege escalation notes for docker, lxd, adm, proxy, logs, host rules, and container abuse.
icon: users
---

# User Groups

Dangerous local group memberships can expose privileged resources without requiring a kernel exploit. Groups such as docker, lxd, adm, or proxy may grant host control, sensitive log access, or configuration paths useful for lateral movement and root escalation.

## Methodology

* Run `id` and `groups` to identify privileged local memberships.
* Map each group to the resource it exposes, such as Docker sockets, LXD containers, logs, or proxy configuration.
* Exploit only the confirmed group path and keep command output for reporting.

## Quick Checks

```bash
id
groups
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>docker Group Abuse</h4></td><td>Use docker group access to mount the host filesystem and gain root.</td><td><a href="docker-group-linux-privilege-escalation.md">docker-group-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>adm Group Log Access</h4></td><td>Read privileged logs to recover credentials and tokens.</td><td><a href="adm-group-linux-privilege-escalation.md">adm-group-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>lxd Group Abuse</h4></td><td>Use lxd group access to mount host paths inside privileged containers.</td><td><a href="lxd-group-linux-privilege-escalation.md">lxd-group-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>proxy Group Abuse</h4></td><td>Abuse proxy group access to inspect or alter proxy-controlled traffic.</td><td><a href="proxy-group-linux-privilege-escalation.md">proxy-group-linux-privilege-escalation.md</a></td></tr></tbody></table>


<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>docker Group Abuse</h4></td><td>Use docker group access to mount the host filesystem and gain root.</td><td><a href="docker-group-linux-privilege-escalation.md">docker-group-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>adm Group Log Access</h4></td><td>Read privileged logs to recover credentials and tokens.</td><td><a href="adm-group-linux-privilege-escalation.md">adm-group-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>lxd Group Abuse</h4></td><td>Use lxd group access to mount host paths inside privileged containers.</td><td><a href="lxd-group-linux-privilege-escalation.md">lxd-group-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-users" style="color:$primary;">:users:</i></h3></td><td><h4>proxy Group Abuse</h4></td><td>Abuse proxy group access to inspect or alter proxy-controlled traffic.</td><td><a href="proxy-group-linux-privilege-escalation.md">proxy-group-linux-privilege-escalation.md</a></td></tr></tbody></table>
