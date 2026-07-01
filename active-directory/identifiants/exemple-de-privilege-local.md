---
description: >-
  Active Directory security notes for Local Privilege Example, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Local Privilege Example

### Add a domain user to the local Administrators group

In the lab, you can add `user1` to the local administrators group:

```bash
net localgroup administradores whoami\user1 /add
```

Depending on the system language, the group may be called:

```bash
Administrateurs
Administradores
Administrators
```

This step allows `user1` to gain local privileges on the machine.

### Objective

With local administrator privileges, a user can access more sensitive information on the workstation.

This potentially includes:

* protected processes;
* system files;
* certaines zones du registre ;
* sessions in memory;
* les secrets locaux.
