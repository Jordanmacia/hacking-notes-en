---
description: >-
  Linux permission misconfiguration notes for writable files, /etc/passwd abuse, Smart Enumeration, and least privilege checks.
icon: shield-halved
---

# Linux Permissions

{% hint style="info" %}
Permission misconfigurations expose sensitive files, writable paths, or administrator-only actions to low-privileged users. Always validate writable files, ownership, group access, and execution context.
{% endhint %}

```bash
find / -writable 2>/dev/null
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-search" style="color:$primary;">:search:</i></h3></td><td><h4>Smart Enumeration</h4></td><td></td><td><a href="outil-smart-enumeration-linux-privilege-escalation.md">outil-smart-enumeration-linux-privilege-escalation.md</a></td></tr><tr><td><h3><i class="fa-file" style="color:$primary;">:file:</i></h3></td><td><h4>/etc/passwd Write Abuse</h4></td><td></td><td><a href="gestion-des-droits-etc-passwd-linux-privilege-escalation.md">gestion-des-droits-etc-passwd-linux-privilege-escalation.md</a></td></tr></tbody></table>
