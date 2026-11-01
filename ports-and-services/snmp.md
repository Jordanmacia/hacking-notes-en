---
title: "SNMP Cheat Sheet: Enumeration, Access and Attack Paths"
description: "Use focused SNMP queries to recover system details, running processes, interfaces and exposed command arguments."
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
# SNMP

**Default ports:** 161/UDP for queries; 162/UDP is commonly used for traps

Use focused SNMP queries to recover system details, running processes, interfaces and exposed command arguments.

## Quick start

{% code title="Bash variables" overflow="wrap" %}
```bash
TARGET=192.0.2.10
COMMUNITY=public
```
{% endcode %}


{% code title="Identify SNMP over UDP" overflow="wrap" %}
```bash
sudo nmap -sU -sV -p 161 --script snmp-info "$TARGET"
```
{% endcode %}

`snmp-info` probes SNMPv3 engine information. An `open|filtered` result alone does not confirm a responding agent.

<details open>

<summary>Validate a community and query useful subtrees</summary>

{% code title="Test one community with a small system subtree" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -t 2 -r 1 -On "$TARGET" 1.3.6.1.2.1.1
```
{% endcode %}


For v1/v2c, the community controls the accessible view. `public` is a candidate, not a guaranteed credential. Change to `-v1` only if needed.

{% code title="Inspect process names, paths and arguments where exposed" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.25.4.2.1
```
{% endcode %}


{% code title="Inspect addresses and extended-command output" overflow="wrap" %}
```bash
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.2.1.4.20
snmpwalk -v2c -c "$COMMUNITY" -On "$TARGET" 1.3.6.1.4.1.8072.1.3.2
```
{% endcode %}


The NET-SNMP-EXTEND-MIB subtree is implementation-specific. Exposed arguments or script output may reveal credentials, jobs or internal endpoints, as in the original notes.

</details>

<details open>

<summary>SNMPv3 and access boundaries</summary>

{% code title="Query SNMPv3 with known authPriv credentials" overflow="wrap" %}
```bash
snmpwalk -v3 -l authPriv -u audit -a SHA -A 'AUTH_PASSPHRASE' -x AES -X 'PRIV_PASSPHRASE' "$TARGET" 1.3.6.1.2.1.1
```
{% endcode %}


Match the configured security level and algorithms. SNMPv3 uses users and security parameters rather than a v2c community. Read access does not establish write access; writable configuration can have a different impact and must be assessed separately.

</details>

## Troubleshooting

| Symptom | Check next |
| --- | --- |
| Timeout | Check UDP reachability, version, community or v3 parameters, and source-address restrictions. |
| No Such Object | The agent may not implement that MIB or may hide it from this view. |
| Unknown Object Identifier locally | Use numeric OIDs and `-On`; missing local MIB files do not prove missing remote data. |

## References and next steps

- [Net-SNMP snmpwalk](https://www.net-snmp.org/docs/man/snmpwalk.html)
- [Net-SNMP authentication options](https://www.net-snmp.org/docs/man/snmpcmd.html)
- [Nmap SNMPv3 discovery](https://nmap.org/nsedoc/scripts/snmp-info.html)
- [Extended SNMP reference](../cheat-sheets/snmp-enumeration.md)
