---
title: "161 - SNMP"
description: "Community discovery, useful OIDs, process information, extend output and SNMPv3 queries."
icon: circle-nodes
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

# 161 - SNMP

<p><i class="fa-circle-nodes" style="color:cyan;">:circle-nodes:</i> <strong>161/UDP</strong></p>

<details open>

<summary>Discovery and communities</summary>

{% code title="Identify SNMP over UDP" overflow="wrap" %}
```bash
TARGET=192.0.2.10
COMMUNITY=public

sudo nmap -sU -sV -p 161 --script snmp-info "$TARGET"
```
{% endcode %}

{% code title="Check a focused community list" overflow="wrap" %}
```bash
onesixtyone -c communities.txt "$TARGET"
```
{% endcode %}

{% code title="Query the system subtree" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -t 2 -r 1 -On "$TARGET" 1.3.6.1.2.1.1
```
{% endcode %}

</details>

<details open>

<summary>Processes, interfaces and exposed output</summary>

{% code title="Read process names, paths and arguments" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.25.4.2.1
```
{% endcode %}

{% code title="Read interfaces and addresses" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.2.2
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.4.20
```
{% endcode %}

{% code title="Read NET-SNMP extend output" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.4.1.8072.1.3.2
```
{% endcode %}

Exposed arguments and extend output may contain credentials or job details. Availability depends on the agent and its permitted view.

</details>

<details open>

<summary>Bulk queries and SNMPv3</summary>

{% code title="Retrieve a subtree with GETBULK" overflow="wrap" %}
```bash
snmpbulkwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1
```
{% endcode %}

{% code title="Query SNMPv3 with known authPriv credentials" overflow="wrap" %}
```bash
snmpwalk -v3 -l authPriv -u audit -a SHA -A 'AUTH_PASSPHRASE' -x AES -X 'PRIV_PASSPHRASE' "$TARGET" 1.3.6.1.2.1.1
```
{% endcode %}

Match the configured user, security level and algorithms. Read access does not establish permission to change configuration.

</details>
