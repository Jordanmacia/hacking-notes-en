---
description: >-
  Active Directory security notes for Search for local administrator access, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: magnifying-glass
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

# Search for local administrator access

### Find machines where user is local admin

{% code overflow="wrap" %}
```powershell
Find-LocalAdminAccess -Verbose
```
{% endcode %}

This command tests on which machines the current user has local administrator rights.

This is a very useful command in the post-compromise enumeration phase in a lab.

<figure><img src="../../.gitbook/assets/image (3212).png" alt=""><figcaption></figcaption></figure>

### List local administrators on multiple machines

{% code overflow="wrap" %}
```powershell
Invoke-EnumerateLocalAdmin -Verbose
```
{% endcode %}

This command allows you to identify local administrators on multiple hosts in the domain.

<figure><img src="../../.gitbook/assets/image (3213).png" alt=""><figcaption></figcaption></figure>

### Find user sessions in a group

{% code overflow="wrap" %}
```powershell
Invoke-UserHunter -GroupName "RDPUsers"
```
{% endcode %}

This command searches for sessions established by users belonging to the `RDPUsers` group.

This command searches for sessions established by users belonging to the `RDPUsers` group.

This can help identify:

* on which machines a group is active;
* where some interesting users are connected;
* which machines deserve further analysis.
