---
title: "LDAP Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Discover directory naming contexts, bind with the correct identity, and retrieve useful attributes without confusing anonymous RootDSE access with unrestricted directory access."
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
# LDAP

**Default ports:** 389/TCP LDAP or STARTTLS; 636/TCP LDAPS; 3268/3269 TCP Global Catalog

Discover directory naming contexts, bind with the correct identity, and retrieve useful attributes without confusing anonymous RootDSE access with unrestricted directory access.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DC=dc01.lab.example
DOMAIN=lab.example
USER=analyst
BASE_DN=DC=lab,DC=example
```
{% endcode %}


{% code title="Read RootDSE without credentials" overflow="wrap" %}
```bash
ldapsearch -LLL -x -H "ldap://$TARGET" -s base -b "" namingContexts defaultNamingContext dnsHostName
```
{% endcode %}


<details open>

<summary>Bind and enumerate directory objects</summary>

{% code title="Test anonymous access to the directory" overflow="wrap" %}
```bash
ldapsearch -LLL -x -H "ldap://$TARGET" -b "$BASE_DN" -z 20 '(objectClass=*)' dn
```
{% endcode %}


RootDSE can be public even when subtree searches require authentication. `-x` selects simple authentication; `-D` and a password turn it into an authenticated simple bind.

{% code title="Query users through LDAPS; password is prompted" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -H "ldaps://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" -E pr=500/noprompt '(&(objectCategory=person)(objectClass=user))' sAMAccountName description info memberOf
```
{% endcode %}


Resolve `$DC` to the target and use a CA file that trusts its certificate. Review notes and descriptions for exposed secrets; group membership is a starting point for access analysis.

{% code title="Inspect groups and membership" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -H "ldaps://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" '(objectClass=group)' cn member
```
{% endcode %}


{% code title="Locate computers and service principals" overflow="wrap" %}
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


For Global Catalog searches, use `ldap://$DC:3268` with the appropriate protection or `ldaps://$DC:3269`. The catalog contains a partial attribute set; missing fields may require a query to the owning domain controller. LDAP signing, TLS and channel binding are separate controls.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Invalid credentials (49) | Check bind identity format, account state and domain; distinguish authentication failure from insufficient access. |
| Strong(er) authentication required | Try a trusted LDAPS or required STARTTLS connection; inspect server policy. |
| Size limit exceeded or incomplete results | Use paged results and a narrower filter; verify the search base. |

## References and next steps

- [OpenLDAP ldapsearch source and option reference](https://github.com/openldap/openldap/blob/master/doc/man/man1/ldapsearch.1)
- [Microsoft AD port requirements](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/service-overview-and-network-port-requirements)
- [Anonymous LDAP: Cascade](../hackthebox/windows-medium/cascade.md)
- [Directory credentials: Support](../hackthebox/windows-easy/support-hackthebox-writeup.md)
- [AD enumeration methodology](../active-directory/enumeration/README.md)
