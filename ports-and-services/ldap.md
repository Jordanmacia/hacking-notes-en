---
title: "389/636/3268/3269 - LDAP"
description: "Naming contexts, authenticated directory searches, users, groups and service principals."
icon: address-book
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
  tags:
    visible: false
---

# 389/636/3268/3269 - LDAP

<p><i class="fa-address-book" style="color:purple;">:address-book:</i> <strong>389 / 636 / 3268 / 3269 TCP</strong></p>

<details open>

<summary>Naming contexts and anonymous access</summary>

{% code title="Read RootDSE" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DC=dc01.lab.example
DOMAIN=lab.example
USER=analyst
BASE_DN=DC=lab,DC=example

ldapsearch -LLL -x -H "ldap://$TARGET" -s base -b "" namingContexts defaultNamingContext dnsHostName
```
{% endcode %}

{% code title="Check anonymous subtree access" overflow="wrap" %}
```bash
ldapsearch -LLL -x -H "ldap://$TARGET" -b "$BASE_DN" -z 20 '(objectClass=*)' dn
```
{% endcode %}

</details>

<details open>

<summary>Users, groups and SPNs</summary>

Resolve `$DC` and trust its certificate with `lab-ca.pem`. `-W` prompts for the password.

{% code title="Read users and useful attributes" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -H "ldaps://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" -E pr=500/noprompt '(&(objectCategory=person)(objectClass=user))' sAMAccountName description info memberOf
```
{% endcode %}

{% code title="Read groups and members" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -H "ldaps://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" '(objectClass=group)' cn member
```
{% endcode %}

{% code title="Find computers and service principals" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -H "ldaps://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" '(|(objectClass=computer)(servicePrincipalName=*))' sAMAccountName dNSHostName servicePrincipalName
```
{% endcode %}

</details>

<details open>

<summary>STARTTLS and Global Catalog</summary>

{% code title="Require STARTTLS on port 389" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -ZZ -H "ldap://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" -s base distinguishedName
```
{% endcode %}

Global Catalog uses 3268 or TLS on 3269 and exposes a partial attribute set. Query the owning DC when an attribute is missing.

</details>
