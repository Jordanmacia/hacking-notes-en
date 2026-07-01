---
description: >-
  Active Directory security notes for Interactive authentication, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Interactive authentication

#### Definition

Authentication is said to be **interactive** when the user directly provides their connection information.

Exemples :

* connection via the Windows login screen;
* local session opening;
* direct entry of a username and password.

In this case, the **LSA** performs interactive authentication.

If authentication succeeds:

1. a logon session is created;
2. credentials are stored for the session;
3. an access token is generated;
4. processes launched by the user inherit this security context.

<figure><img src="../../.gitbook/assets/image (3287).png" alt="" width="384"><figcaption></figcaption></figure>
