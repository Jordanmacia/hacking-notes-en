---
description: >-
  Active Directory security notes for Password Spraying, covering enumeration, Kerberos, credentials, ACL abuse, lateral movement, exploitation workflow, and validation steps.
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

# Password Spraying

#### 1. Principle

Password Spraying consists of testing the same password on several user accounts.

Unlike a classic brute force attack, which tests many passwords on a single user, password spraying generally tests a small number of passwords on many users.

This technique is used to identify accounts sharing the same password.

#### 2. Attention in real environment

In a real environment, this technique must be used with great caution.

Repeated authentication attempts may cause:

* le verrouillage de comptes ;
* security alerts;
* detection by the EDR, SIEM or SOC team;
* an operational impact on users.

#### 3. Listing user descriptions

Before launching password spraying, it may be useful to consult the user account descriptions.

Some descriptions may contain sensitive information, sometimes even passwords left by mistake.

PowerView command:

{% code overflow="wrap" %}
```powershell
Get-NetUser | select name,description
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3280).png" alt=""><figcaption></figcaption></figure>

#### 4. Loading DomainPasswordSpray

{% embed url="https://github.com/dafthack/DomainPasswordSpray/blob/master/DomainPasswordSpray.ps1" %}

{% code overflow="wrap" %}
```powershell
. .\DomainPasswordSpray.ps1
```
{% endcode %}

#### 5. Creating a list of users

We extract the list of domain users into a text file:

{% code overflow="wrap" %}
```powershell
Get-NetUser | Select-Object -ExpandProperty name | Out-File C:\Users\user1\Desktop\users.txt
```
{% endcode %}

#### 6. Launching password spraying

We then launch password spraying with the chosen password:

{% code overflow="wrap" %}
```powershell
Invoke-DomainPasswordSpray -UserList .\users.txt -Password "Password1@" -Verbose
```
{% endcode %}

<figure><img src="../../.gitbook/assets/image (3281).png" alt=""><figcaption></figcaption></figure>

This command tests the `Password1@` password on the users present in the `users.txt` file.

If some accounts use this password, the tool will show them as successful authentications.
