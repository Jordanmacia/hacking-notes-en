---
description: >-
  Active Directory security notes for Sensitive Rights to Identify, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Sensitive Rights to Identify

When analyzing ACLs, certain rights are particularly important.

| Droit               | Impact potentiel                               |
| ------------------- | ---------------------------------------------- |
| `GenericAll`        | Full control over the object                   |
| `GenericWrite`      | Modification of several object attributes      |
| `WriteOwner` | Possibility to change the owner |
| `WriteDACL` | Ability to modify permissions |
| `WriteMembers` | Ability to add members to a group |
| `AllExtendedRights` | Access to several sensitive extended rights |

These rights can create privilege paths in Active Directory.
