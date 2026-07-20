---
description: >-
  Active Directory security notes for Difference between AS-REP Roasting and
  Kerberoasting, covering enumeration, Kerberos, credentials, ACL abuse, lateral
  movement, exploitation workflow, and validatio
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

# Difference between AS-REP Roasting and Kerberoasting

| Technical       | Target                         | Condition                  | Authentication required | Data retrieved       |
| --------------- | ------------------------------ | -------------------------- | ----------------------- | -------------------- |
| AS-REP Roasting | Users without Kerberos preauth | `DONT_REQ_PREAUTH` enabled | No, in some cases       | Encrypted AS-REP     |
| Kerberoasting   | Accounts with SPN              | Service account with SPN   | Yes, generally          | Encrypted TGS ticket |
