---
description: Understand Windows integrity levels and their impact on service interaction during privilege escalation.
icon: layer-group
tags:
  - windows-integrity-levels
  - whoami-groups
  - service-permissions
  - windows-privilege-escalation
layout:
  tags:
    visible: false
---

# Windows Integrity Levels

Windows integrity levels (`Low`, `Medium`, `High`, `System`) control how processes interact with other processes and securable objects. A `High` integrity context can enable local administrative actions when service permissions also allow them.

## Detection

```powershell
whoami /groups
```

<figure><img src="../../.gitbook/assets/image (2451).png" alt="Windows integrity level in whoami /groups output"><figcaption></figcaption></figure>

## Service Permission Check

A higher integrity context may allow actions that fail from a normal medium-integrity shell. When service permissions are involved, confirm the integrity level first and then move to the dedicated service misconfiguration workflow.

<figure><img src="../../.gitbook/assets/image (1102).png" alt="Windows service permission review"><figcaption></figcaption></figure>

{% content-ref url="../vulnerable-services-and-processes/windows-service-misconfigurations.md" %}
[windows-service-misconfigurations.md](../vulnerable-services-and-processes/windows-service-misconfigurations.md)
{% endcontent-ref %}

## Key Points

* Integrity level alone is not enough; service permissions matter too.
* Always confirm the service execution context before declaring a privilege escalation path.
* If service configuration is the path, keep the exploitation notes in the service section to avoid mixing concepts.
