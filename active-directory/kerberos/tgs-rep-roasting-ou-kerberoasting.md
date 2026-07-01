---
description: >-
  Active Directory security notes for TGS-REP Roasting / Kerberoasting, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: ticket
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

# TGS-REP Roasting / Kerberoasting

### Principle

**Kerberoasting** involves querying Kerberos service tickets for accounts with an **SPN**, then attempting to break the encrypted portion of the ticket offline.

An **SPN**, or **Service Principal Name**, associates a service with an Active Directory account.

Exemples de SPN :

{% code overflow="wrap" %}
```bash
HTTP/webserver.whoami.local
MSSQLSvc/sql01.whoami.local
CIFS/ws01.whoami.local
MailSrv/MS01.corp.local
```
{% endcode %}

### Objective

L’objectif du Kerberoasting est de cibler des comptes de service.

If the service account password is weak, the recovered ticket may be cracked offline.

### Check a computer’s SPNs

With PowerView:

{% code overflow="wrap" %}
```bash
Get-NetComputer -Identity WS01
```
{% endcode %}

We can see default SPNs like:

{% code overflow="wrap" %}
```powershell
RestrictedKrbHost/WS01
HOST/WS01
RestrictedKrbHost/WS01.whoami.local
HOST/WS01.whoami.local
```
{% endcode %}

<figure><img src="../../.gitbook/assets/{803A3F8F-A1C7-4D8B-BDB3-664CA62B4858}.png" alt=""><figcaption></figcaption></figure>
