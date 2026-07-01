---
description: >-
  Active Directory security notes for Observing Kerberos with Wireshark, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Observing Kerberos with Wireshark

### Observing an authentication

We open Wireshark, then connect with a user, for example:

```
user1
```

In Wireshark, you can filter Kerberos traffic with:

```
kerberos
```

We then observe the exchanges:

```bash
AS-REQ
AS-REP
TGS-REQ
TGS-REP
```

<figure><img src="../../.gitbook/assets/{BB1E1E17-1E72-4CFA-9A55-5C93C28496AC}.png" alt=""><figcaption></figcaption></figure>

### Example with access to a share without permissions

From `user2`, we try to access an administrative share:

```
cd \\WS01\C$
```

In Wireshark, we can observe:

```
TGS-REQ
TGS-REP
SMB Access Denied
```

<figure><img src="../../.gitbook/assets/{BEAA2E5F-3867-4FF0-8690-E2E5E50AF4F8}.png" alt=""><figcaption></figcaption></figure>

This means that:

1. the user querys a service ticket;
2. the KDC issues the ticket;
3. the ticket is presented to the server;
4. the server refuses access because of SMB or NTFS permissions.

### Ticket and Authenticator

When accessing a service, the client generally sends:

* a service ticket;
* un authenticator.

The ticket proves that the KDC authorized access to the service.

The authenticator allows you to prove that the customer is indeed the one using the ticket.

<figure><img src="../../.gitbook/assets/{1F228000-B616-47CB-B34B-20A5DB584B21}.png" alt=""><figcaption></figcaption></figure>
