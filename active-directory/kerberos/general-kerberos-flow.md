---
description: >-
  Active Directory security notes for General Kerberos Flow, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# General Kerberos Flow

### Step 1 — AS-REQ

When a user logs in, their client sends a query to the KDC:

```bash
AS-REQ
```

This query corresponds to the initial authentication query.

### Step 2 — AS-REP

If the authentication is valid, the KDC returns a response:

```bash
AS-REP
```

This response notably contains a **TGT**, or **Ticket Granting Ticket**.

The TGT can be seen as a general ticket allowing you to query service tickets.

### Step 3 - TGS-REQ

When the user wants to access a resource, for example a network share, he presents his TGT to the KDC.

The client then sends:

```bash
TGS-REQ
```

This request queries a ticket for a specific service.

### Step 4 — TGS-REP

The KDC checks the TGT and returns a service ticket:

```bash
TGS-REP
```

This ticket is specific to the requested service.

### Step 5 — Access to the resource

The client presents the service ticket to the target server.

For example, to access:

```bash
//WS01/C$
```

The client submits a service ticket to server `WS01`.

If the ticket is valid but the user does not have the necessary permissions on the share, authentication may succeed but SMB access will be denied.
