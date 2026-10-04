---
title: Kerberos Attacks
description: >-
  Kerberos ticket inspection, service principal checks and delegation relationships in Windows domains.
icon: wifi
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

# Kerberos Attacks

{% hint style="info" %}
**What are Kerberos Attacks?**

Kerberos authenticates identities using tickets issued by a trusted domain controller. Attack paths arise from weak service-account secrets, missing preauthentication, delegation rights or compromised ticket-signing material. Inspect the relevant identity and directory permissions before interpreting a ticket or delegation finding.
{% endhint %}

Windows commands run in the current logon session. Directory queries require the ActiveDirectory PowerShell module and access to a domain controller.

<details open>

<summary>Ticket & Domain Context</summary>

{% code title="Inspect cached tickets in the current Windows session" overflow="wrap" %}
```powershell
klist
```
{% endcode %}

{% code title="Inspect the cached ticket-granting ticket" overflow="wrap" %}
```powershell
klist tgt
```
{% endcode %}

{% code title="Locate a domain controller" overflow="wrap" %}
```powershell
nltest /dsgetdc:demo.example
```
{% endcode %}

{% code title="Request a ticket for a specific service principal" overflow="wrap" %}
```powershell
klist get HTTP/web.demo.example
```
{% endcode %}

</details>

<details open>

<summary>Service Account Exposure</summary>

{% code title="Find user accounts holding service principals" overflow="wrap" %}
```powershell
Get-ADUser -LDAPFilter '(servicePrincipalName=*)' -Properties ServicePrincipalName,PasswordLastSet | Select-Object SamAccountName,ServicePrincipalName,PasswordLastSet
```
{% endcode %}

{% code title="Find accounts with Kerberos preauthentication disabled" overflow="wrap" %}
```powershell
Get-ADUser -Filter 'DoesNotRequirePreAuth -eq $true' -Properties DoesNotRequirePreAuth | Select-Object SamAccountName
```
{% endcode %}

{% code title="List service principals on a named account" overflow="wrap" %}
```powershell
setspn -L demo\websvc
```
{% endcode %}

{% code title="Check for duplicate service principals" overflow="wrap" %}
```powershell
setspn -X
```
{% endcode %}

</details>

<details open>

<summary>Delegation Paths</summary>

{% code title="Find user accounts trusted for unconstrained delegation" overflow="wrap" %}
```powershell
Get-ADUser -Filter 'TrustedForDelegation -eq $true' -Properties TrustedForDelegation | Select-Object SamAccountName
```
{% endcode %}

{% code title="Find computers trusted for unconstrained delegation" overflow="wrap" %}
```powershell
Get-ADComputer -Filter 'TrustedForDelegation -eq $true' -Properties TrustedForDelegation | Select-Object Name
```
{% endcode %}

{% code title="Inspect constrained delegation targets on an account" overflow="wrap" %}
```powershell
Get-ADUser websvc -Properties msDS-AllowedToDelegateTo | Select-Object SamAccountName,msDS-AllowedToDelegateTo
```
{% endcode %}

{% code title="Inspect resource-based delegation access on a computer" overflow="wrap" %}
```powershell
Get-ADComputer APP01 -Properties PrincipalsAllowedToDelegateToAccount | Select-Object Name,PrincipalsAllowedToDelegateToAccount
```
{% endcode %}

</details>
