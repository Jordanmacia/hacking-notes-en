---
title: SNMP Enumeration
description: >-
  SNMP service discovery, scoped MIB queries and SNMPv3 authentication checks.
icon: ticket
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

# SNMP Enumeration

{% hint style="info" %}
**What is SNMP Enumeration?**

SNMP exposes device management information through object identifiers and access-controlled views. Community strings govern older protocol versions, while SNMPv3 can provide authenticated and encrypted requests. The response depends on the configured view as well as the supplied identity.
{% endhint %}

Use numeric OIDs if local MIB definitions are unavailable. SNMPv3 examples require matching device algorithms and configured credentials.

<details open>

<summary>Service & System Context</summary>

{% code title="Locate an SNMP endpoint over UDP" overflow="wrap" %}
```bash
nmap -sU -p161 --script snmp-info 192.0.2.10
```
{% endcode %}

{% code title="Read system identity with a configured community" overflow="wrap" %}
```bash
snmpget -v2c -c COMMUNITY 192.0.2.10 .1.3.6.1.2.1.1.1.0
```
{% endcode %}

{% code title="Walk only the system subtree" overflow="wrap" %}
```bash
snmpwalk -v2c -c COMMUNITY -On 192.0.2.10 .1.3.6.1.2.1.1
```
{% endcode %}

{% code title="Read device uptime" overflow="wrap" %}
```bash
snmpget -v2c -c COMMUNITY 192.0.2.10 .1.3.6.1.2.1.1.3.0
```
{% endcode %}

</details>

<details open>

<summary>Interfaces & Host Resources</summary>

{% code title="Inspect interface names" overflow="wrap" %}
```bash
snmpwalk -v2c -c COMMUNITY -On 192.0.2.10 .1.3.6.1.2.1.2.2.1.2
```
{% endcode %}

{% code title="Inspect the IP address table" overflow="wrap" %}
```bash
snmpwalk -v2c -c COMMUNITY -On 192.0.2.10 .1.3.6.1.2.1.4.20
```
{% endcode %}

{% code title="Inspect exposed host process names" overflow="wrap" %}
```bash
snmpwalk -v2c -c COMMUNITY -On 192.0.2.10 .1.3.6.1.2.1.25.4.2.1.2
```
{% endcode %}

{% code title="Inspect exposed installed-software names" overflow="wrap" %}
```bash
snmpwalk -v2c -c COMMUNITY -On 192.0.2.10 .1.3.6.1.2.1.25.6.3.1.2
```
{% endcode %}

</details>

<details open>

<summary>Request Controls & SNMPv3</summary>

{% code title="Limit retries and request timeout" overflow="wrap" %}
```bash
snmpwalk -v2c -c COMMUNITY -t 2 -r 1 -On 192.0.2.10 .1.3.6.1.2.1.1
```
{% endcode %}

{% code title="Use a scoped GETBULK walk" overflow="wrap" %}
```bash
snmpbulkwalk -v2c -c COMMUNITY -Cr10 192.0.2.10 .1.3.6.1.2.1.2
```
{% endcode %}

{% code title="Query an authenticated and encrypted SNMPv3 session" overflow="wrap" %}
```bash
snmpget -v3 -l authPriv -u SNMP_USER -a SHA -A AUTH_PASSWORD -x AES -X PRIV_PASSWORD 192.0.2.10 .1.3.6.1.2.1.1.1.0
```
{% endcode %}

</details>
