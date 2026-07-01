---
description: >-
  Active Directory security notes for Non-interactive authentication, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: key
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

# Non-interactive authentication

#### Definition

Non-interactive authentication is used after successful interactive authentication.

In this case, the user does not re-enter their credentials.

Windows reuses already established information to access network services.

Exemples :

* access to an SMB share;
* connection to another machine;
* access to a remote service;
* Using Kerberos to query a service ticket.

<figure><img src="../../.gitbook/assets/image (3288).png" alt="" width="370"><figcaption></figcaption></figure>

#### Example in the lab

From an authenticated session, you can access an administrative share:

```bash
cd \\WS01\c$
```

If the user has the necessary rights, Windows does not necessarily ask for the credentials again.

The system reuses the existing session and network authentication mechanism, often via Kerberos.

{% embed url="https://learn.microsoft.com/en-us/sysinternals/downloads/logonsessions" %}
