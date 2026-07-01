---
description: >-
  Active Directory security notes for LDAP Search, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
icon: magnifying-glass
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

# LDAP Search

### Test anonymous LDAP access

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -b "DC=whoami,DC=local"
```
{% endcode %}

This command attempts to query LDAP without authentication.

In many modern environments, anonymous access is limited or disabled.

### LDAP connection with credentials

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "DC=whoami,DC=local"
```
{% endcode %}

Explanation:

| Option | Role                                |
| ------ | ----------------------------------- |
| `-x` | Simple authentication |
| `-H` | LDAP server address |
| `-D` | Identity used to log in |
| `-w` | Password |
| `-b` | Search DN database |

<figure><img src="../../.gitbook/assets/image (3214).png" alt=""><figcaption></figcaption></figure>

### List users in `CN=Users`

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=Users,DC=whoami,DC=local"
```
{% endcode %}

Here, we are looking in the standard container `Users`.

### List an OU

If the users are in an organizational unit, we use `OU` instead of `CN`:

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "OU=Users,DC=whoami,DC=local"
```
{% endcode %}

Important difference:

| Element | Meaning |
| ------- | ----------------------------------------- |
| `CN`    | Common Name, container, or standard object |
| `OU`    | Organizational Unit                       |
| `DC`    | Domain Component                          |

### Search for a specific user

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=user1,CN=Users,DC=whoami,DC=local"
```
{% endcode %}

This command directly targets the `user1` object.

<figure><img src="../../.gitbook/assets/image (3215).png" alt=""><figcaption></figcaption></figure>

### List computers

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=computers,DC=whoami,DC=local"
```
{% endcode %}

Please note: in Active Directory, the standard container is generally called `CN=Computers`.

### List the built-in Administrators group

{% code overflow="wrap" %}
```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=Administradores,CN=Builtin,DC=whoami,DC=local"
```
{% endcode %}

This command targets the built-in local group `Administradores` in the `Builtin` container.

<figure><img src="../../.gitbook/assets/image (3216).png" alt=""><figcaption></figcaption></figure>

### Find the DN of a user

```bash
ldapsearch -x -H ldap://172.16.0.100 -D 'WHOAMI\user1' -w 'password' -b "CN=user1,CN=Users,DC=whoami,DC=local" | grep dn
```

Example result:

```bash
CN=user1,CN=Users,DC=whoami,DC=local
```

* The **DN**, or **Distinguished Name**, is the full LDAP path of the object.
