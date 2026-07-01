---
description: >-
  Active Directory security notes for Difference between SAM, LSASS, LSA and MSCache, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Difference between SAM, LSASS, LSA and MSCache

| Element | Role | Main content |
| ------- | ------------------------------- | ----------------------------------------------------------- |
| SAM     | Base locale des comptes Windows | Hashes des comptes locaux                                   |
| LSASS | Windows Security Process | Sessions, tokens, secrets in memory |
| LSA | Local Safety Authority | Managing authentication and security policies |
| MSCache | Domain connection cache | Domain Account Cache Hashes |
