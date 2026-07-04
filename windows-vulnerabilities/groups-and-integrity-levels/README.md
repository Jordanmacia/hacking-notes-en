---
description: Interpret whoami /groups output, Windows integrity levels, and service interaction paths during local privilege escalation.
icon: users-gear
hidden: true
noIndex: true
noRobotsIndex: true
tags:
  - windows-groups
  - whoami-groups
  - windows-integrity-levels
  - windows-service-permissions
  - windows-privilege-escalation
layout:
  tags:
    visible: false
---

# Windows Groups and Integrity Levels

`whoami /groups` helps identify the current groups and process integrity level. These values indicate whether the user may interact with more privileged services, processes, or security objects.

```powershell
whoami /groups
```

<table data-view="cards" data-full-width="false" data-search="false"><thead><tr><th></th><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><h3><i class="fa-layer-group" style="color:$primary;">:layer-group:</i></h3></td><td><h4>Windows Integrity Levels</h4></td><td>Understand Low, Medium, High, and System integrity levels and their impact on service interaction.</td><td><a href="windows-integrity-levels.md">windows-integrity-levels.md</a></td></tr></tbody></table>
