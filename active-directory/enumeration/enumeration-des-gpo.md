---
description: >-
  Active Directory security notes for GPO enumeration, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# GPO enumeration

### List read GPO

{% code overflow="wrap" %}
```ps
Get-NetGPO
```
{% endcode %}

Afficher seulement les noms :

{% code overflow="wrap" %}
```bash
Get-NetGPO | select displayname
```
{% endcode %}

GPOs, or **Group Policy Objects**, allow you to apply security or configuration policies.

Elles peuvent contenir des informations importantes comme :

* login scripts;
* configurations locales ;
* firewall rules;
* security settings;
* user restrictions;
* local groups configured by GPO.

### GPOs linked to a computer

This command allows you to identify the GPOs applied to a specific machine.

{% code overflow="wrap" %}
```powershell
Get-NetGPO -ComputerIdentify WS02
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3209).png" alt=""><figcaption></figcaption></figure>
