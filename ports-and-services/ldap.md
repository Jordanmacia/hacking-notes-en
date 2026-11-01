---
title: "LDAP Cheat Sheet: Bind, Users, Groups and Directory Queries"
description: "LDAP naming contexts, anonymous and authenticated queries, user attributes, groups and Global Catalog access."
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

<p><i class="fa-address-book" style="color:purple;">:address-book:</i> <strong>389 / 636 / 3268 / 3269 TCP</strong></p>

**Port details:** 389/TCP LDAP or STARTTLS; 636/TCP LDAPS; 3268/3269 TCP Global Catalog

## Quick start

{% code title="Read RootDSE without credentials" overflow="wrap" %}
```bash
TARGET=192.0.2.10
DC=dc01.lab.example
DOMAIN=lab.example
USER=analyst
BASE_DN=DC=lab,DC=example

ldapsearch -LLL -x -H "ldap://$TARGET" -s base -b "" namingContexts defaultNamingContext dnsHostName
```
{% endcode %}


<details open>

<summary>Bind and enumerate directory objects</summary>

RootDSE access does not imply subtree access. `-x` means simple authentication; `-D`/`-W` supply the identity/password. Resolve `$DC`, trust its certificate and inspect user descriptions, notes, memberships and SPNs.

{% code title="Test anonymous access to the directory" overflow="wrap" %}
```bash
ldapsearch -LLL -x -H "ldap://$TARGET" -b "$BASE_DN" -z 20 '(objectClass=*)' dn
```
{% endcode %}

{% code title="Query users through LDAPS; password is prompted" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -H "ldaps://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" -E pr=500/noprompt '(&(objectCategory=person)(objectClass=user))' sAMAccountName description info memberOf
```
{% endcode %}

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

Global Catalog uses 3268 or TLS on 3269 and exposes a partial attribute set. Query the owning DC for missing attributes. Signing, TLS and channel binding are distinct controls.

{% code title="Require STARTTLS on port 389" overflow="wrap" %}
```bash
LDAPTLS_CACERT=./lab-ca.pem ldapsearch -LLL -x -ZZ -H "ldap://$DC" -D "$USER@$DOMAIN" -W -b "$BASE_DN" -s base distinguishedName
```
{% endcode %}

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
