---
icon: network-wired
description: SMB and Active Directory enumeration with rpcclient for users, groups, RIDs, descriptions, and null sessions.
layout:
  description:
    visible: false
---

# rpcclient (SMB Tool)

> An **RPCClient** is a program for making remote procedure calls. It allows a client to execute functions or methods on a remote server, as if they were executed locally. The client sends a request to the server over a network, and the server performs the requested function and returns the result to the client. This communication is commonly used in distributed architectures to facilitate interaction between different systems.

### **Connection to the domain controller**

**1. Initial login without authentication**\
Command to connect to the domain controller without providing a password. The `-N` option tells `rpcclient` not to send a password:

```bash
rpcclient -U "" 10.10.10.175 -N
```

**2. Enumeration of domain users**\
To list domain users:

```bash
enumdomusers
```

<figure><img src="../../.gitbook/assets/image (1567).png" alt=""><figcaption></figcaption></figure>

**3. List of domain groups**\
Command to list domain groups:

```bash
rpcclient -U "" 10.10.10.161 -N -c 'enumdomgroups'
```

<figure><img src="../../.gitbook/assets/image (1569).png" alt=""><figcaption></figcaption></figure>

### **Exploration of users and groups**

**1. Login with password**\
Connecting to the domain controller with a specific password:

```bash
rpcclient -U "<password>" 10.10.10.10
```

<figure><img src="../../.gitbook/assets/image (2095).png" alt=""><figcaption></figcaption></figure>

**2. Identify members of the Administrators group**\
To identify members of the Administrators group (RID `0x200`):

```bash
rpcclient -U "<password>" 10.10.10.10 -c 'querygroupmem 0x200'
```

**3. Get users in a specific group**\
To get users in a specific group (RID `0x1f4`):

```bash
rpcclient -U "<password>" 10.10.10.10 -c 'queryuser 0x1f4'
```

<figure><img src="../../.gitbook/assets/image (2096).png" alt=""><figcaption></figcaption></figure>

**4. List user descriptions**\
To list descriptions for all users:

```bash
rpcclient -U "<password>" 10.10.10.10 -c 'querydispinfo'
```

<div data-full-width="true"><figure><img src="../../.gitbook/assets/image (2097).png" alt=""><figcaption></figcaption></figure></div>

### Domain enumeration

**1. Logging in to the domain with credentials**\
Connecting to the domain controller with credentials:

```bash
rpcclient -U 'ldap%nvEfEK16^1aM4$e7AclUf8x$tRWxPWO1%lmz' 10.10.11.174
```

**2. List of domain users**

To list domain users:

```
enumdomusers
```

<figure><img src="../../.gitbook/assets/image (1541).png" alt=""><figcaption></figcaption></figure>

**3. List of domain groups**\
To list the groups in the domain:

```bash
enumdomgroups
```

<figure><img src="../../.gitbook/assets/image (1543).png" alt=""><figcaption></figcaption></figure>

**4. Description of users**\
To get user descriptions:

```bash
querydispinfo
```

<figure><img src="../../.gitbook/assets/image (1544).png" alt=""><figcaption></figcaption></figure>

**5. Inserting valid users into a file**\
To insert all valid users into a file:

```bash
rpcclient -U 'ldap%nvEfEK16^1aM4$e7AclUf8x$tRWxPWO1%lmz' 10.10.11.174 -c 'enumdomusers' | grep -oP '\[.*?\]' | grep -v 0x |tr -d '[]'
```

<figure><img src="../../.gitbook/assets/image (1545).png" alt=""><figcaption></figcaption></figure>
