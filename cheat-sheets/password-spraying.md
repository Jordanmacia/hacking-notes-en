---
title: Password Spraying
description: >-
  Account policy discovery, candidate preparation and authentication evidence for low-volume password checks.
icon: laptop-code
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: true
  outline:
    visible: true
  pagination:
    visible: true
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: true
---

# Password Spraying

{% hint style="info" %}
**What is Password Spraying?**

Password spraying tests one candidate against multiple identities rather than many candidates against a single account. Lockout counters may be shared across protocols or governed by fine-grained policy, so interpreting outcomes requires the effective policy and authentication event context.
{% endhint %}

The examples make individual authentication checks rather than an unbounded loop. Distinguish bad credentials, locked accounts, disabled accounts and network failures in the resulting logs.

<details open>

<summary>Effective Domain Policy</summary>

{% code title="Inspect the default Active Directory password policy" overflow="wrap" %}
```powershell
Get-ADDefaultDomainPasswordPolicy | Select-Object LockoutThreshold,LockoutDuration,LockoutObservationWindow
```
{% endcode %}

{% code title="Inspect fine-grained password policies" overflow="wrap" %}
```powershell
Get-ADFineGrainedPasswordPolicy -Filter * | Select-Object Name,LockoutThreshold,LockoutDuration,LockoutObservationWindow
```
{% endcode %}

{% code title="Inspect a selected user's resultant fine-grained policy" overflow="wrap" %}
```powershell
Get-ADUserResultantPasswordPolicy -Identity labuser
```
{% endcode %}

{% code title="Inspect Windows account policy locally" overflow="wrap" %}
```powershell
net accounts
```
{% endcode %}

</details>

<details open>

<summary>Candidate & Account Preparation</summary>

{% code title="Remove blank and duplicate usernames while preserving line values" overflow="wrap" %}
```bash
awk 'NF && !seen[$0]++' users.txt > users-unique.txt
```
{% endcode %}

{% code title="Count the candidate account set" overflow="wrap" %}
```bash
wc -l users-unique.txt
```
{% endcode %}

{% code title="Inspect a domain account's locked and enabled state" overflow="wrap" %}
```powershell
Get-ADUser labuser -Properties LockedOut,Enabled | Select-Object SamAccountName,Enabled,LockedOut
```
{% endcode %}

</details>

<details open>

<summary>Individual Checks & Evidence</summary>

{% code title="Check one SMB identity through a prompted password" overflow="wrap" %}
```bash
smbclient -L //192.0.2.10 -U 'DEMO/labuser'
```
{% endcode %}

{% code title="Check one LDAP identity using a password prompt" overflow="wrap" %}
```bash
ldapwhoami -x -H ldaps://dc.demo.example -D 'labuser@demo.example' -W
```
{% endcode %}

{% code title="Inspect recent Windows failure and lockout events" overflow="wrap" %}
```powershell
Get-WinEvent -FilterHashtable @{LogName='Security';Id=4625,4740;StartTime=(Get-Date).AddHours(-1)} | Select-Object TimeCreated,Id,Message
```
{% endcode %}

</details>
