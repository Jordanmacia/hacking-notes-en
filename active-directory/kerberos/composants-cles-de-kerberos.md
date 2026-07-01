---
description: >-
  Active Directory security notes for Key Kerberos Components, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Key Kerberos Components

#### KDC

The **KDC**, or **Key Distribution Center**, is installed on the domain controller.

It is responsible for issuing Kerberos tickets.

It contains two main components:

* **AS** : Authentication Service ;
* **TGS** : Ticket Granting Service.

#### AS — Authentication Service

The **AS** is the part of the KDC responsible for initial user authentication.

It occurs when the user connects to the domain.

#### TGS — Ticket Granting Service

The **TGS** is the part of the KDC responsible for providing tickets to access specific services.

Exemples de services :

* SMB share;
* service HTTP ;
* MSSQL ;
* LDAP ;
* CIFS ;
* service applicatif interne.

#### krbtgt account

In Active Directory, a special account is created by default:

```
krbtgt
```

This account is used by the KDC to sign and encrypt certain Kerberos tickets.

It is extremely sensitive because it is related to how Kerberos authentication works in the domain.

<figure><img src="../../.gitbook/assets/{7BBF6600-3664-4149-8F1E-EEF1CFBBD6E6}.png" alt=""><figcaption></figcaption></figure>
