---
description: >-
  Active Directory security notes for Difference Between ACL, DACL, SACL, and ACE, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: shield-halved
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

# Difference Between ACL, DACL, SACL, and ACE

#Difference between ACL, DACL, SACL and ACE

| Element | Meaning | Role |
| ------- | --------------------------------- | -------------------------------- |
| LCD | Access Control List | Access Control List |
| DACL | Discretionary Access Control List | Defines who has access to the object |
| SACL | System Access Control List | Defines what is audited |
| ACE | Access Control Entry | Individual entry in an ACL |

To remember:

* la **DACL** contrôle les permissions ;
* la **SACL** contrôle l’audit ;
* An **ACE** is a specific line in an ACL.

<figure><img src="../../.gitbook/assets/image (3246).png" alt=""><figcaption></figcaption></figure>
